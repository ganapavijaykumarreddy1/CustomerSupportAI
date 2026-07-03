import os
from typing import List, Optional
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_groq import ChatGroq

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import tempfile

CHROMA_PATH = os.path.join(os.path.dirname(__file__), "chroma_db")

def get_llm(provider: str, api_key: str):
    if provider == "Groq":
        os.environ["GROQ_API_KEY"] = api_key
        return ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    elif provider == "Google Gemini":
        os.environ["GOOGLE_API_KEY"] = api_key
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0)
    raise ValueError(f"Unsupported provider: {provider}")

def get_embeddings(provider: str, api_key: str):
    # Fallback to Gemini for embeddings due to HuggingFace DNS blocks
    from langchain_google_genai import GoogleGenerativeAIEmbeddings
    gemini_key = os.environ.get("GOOGLE_API_KEY")
    return GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-2", google_api_key=gemini_key)

def get_vector_store(provider: str, api_key: str):
    embeddings = get_embeddings(provider, api_key)
    return Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

def ingest_document(file_obj, filename: str, mime_type: str, provider: str, api_key: str) -> int:
    with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(filename)[1]) as temp_file:
        temp_file.write(file_obj.read())
        temp_path = temp_file.name

    try:
        if mime_type == "application/pdf":
            loader = PyPDFLoader(temp_path)
            docs = loader.load()
        elif mime_type == "text/plain":
            loader = TextLoader(temp_path, encoding="utf-8")
            docs = loader.load()
        else:
            raise ValueError(f"Unsupported file type: {mime_type}")

        for doc in docs:
            doc.metadata["source"] = filename

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = text_splitter.split_documents(docs)

        if chunks:
            vector_store = get_vector_store(provider, api_key)
            vector_store.add_documents(chunks)

        return len(chunks)
    finally:
        os.unlink(temp_path)

def generate_rag_response(question: str, provider: str, api_key: str, chat_history: List[dict]) -> str:
    llm = get_llm(provider, api_key)
    vector_store = get_vector_store(provider, api_key)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    system_prompt = (
        "You are an enterprise AI customer support assistant for Global Bank. "
        "Use the following pieces of retrieved context to answer the user's question. "
        "If you don't know the answer based on the context, politely say that you don't know and offer to connect them to a human agent. "
        "Do not hallucinate. Be conversational, polite, and professional.\n\n"
        "Context:\n{context}"
    )

    messages = [("system", system_prompt)]
    for msg in chat_history:
        if msg["role"] == "user":
            messages.append(("human", msg["content"]))
        elif msg["role"] == "assistant":
            messages.append(("ai", msg["content"]))
    
    # We remove the last user message from chat_history and append it as {input}
    # But since st.session_state.messages already contains the latest prompt, 
    # we should handle it carefully. The last message is the current question.
    messages.pop() # Remove the last message from history which is the current user input
    messages.append(("human", "{input}"))

    prompt = ChatPromptTemplate.from_messages(messages)
    
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    rag_chain = (
        {"context": retriever | format_docs, "input": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain.invoke(question)
