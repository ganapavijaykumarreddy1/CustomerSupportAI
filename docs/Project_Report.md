# Project Report: AI Chatbot for Customer Support

## 1. Project Links & Resources
- **Live Demo Application:** [https://customersupportai-gvkr.streamlit.app/](https://customersupportai-gvkr.streamlit.app/)
- **GitHub Repository:** [https://github.com/ganapavijaykumarreddy1/CustomerSupportAI](https://github.com/ganapavijaykumarreddy1/CustomerSupportAI)

## 2. Project Overview & Problem Statement
Modern enterprises face significant challenges in handling a high volume of routine customer support queries efficiently. The goal of this project was to architect and deploy an AI-powered chatbot capable of understanding customer inquiries, providing accurate and contextually relevant information grounded exclusively in company policies, and intelligently escalating complex issues to human support agents when necessary.

## 3. Objectives Met
- **Develop a chatbot using natural language processing:** Architected a highly capable conversational AI leveraging the state-of-the-art **Llama 3.1** Large Language Model (LLM) via Groq, providing near-instantaneous intent understanding and response generation.
- **Train the chatbot to understand and respond to customer queries:** Implemented a robust **Retrieval-Augmented Generation (RAG)** pipeline. Instead of relying on the LLM's generic knowledge (which is prone to hallucination), the system vectorizes a proprietary banking dataset and searches it dynamically.
- **Implement seamless escalation to human support:** Built an explicit, keyword-driven escalation mechanism into the UI. If the AI detects it cannot resolve the issue based on the retrieved context, it offers human assistance. Accepting this prompts the frontend to generate a support ticket, seamlessly handing the user off to human support.

## 4. Technical Solution & Architecture
The project was built using a scalable, modern AI technology stack:
- **Frontend / Communication Channel:** **Streamlit** (Python). Chosen for its ability to rapidly deploy data-driven and conversational user interfaces.
- **Embedding Model:** **Google Gemini** (`models/gemini-embedding-2`). Used to convert raw text documents into semantic vector representations for spatial searching.
- **Vector Database:** **ChromaDB**. An open-source vector database used to permanently store the embedded company documents locally, ensuring data privacy and rapid retrieval.
- **LLM (Inference Engine):** **Groq API** (`llama-3.1-8b-instant`). Utilized for its specialized Language Processing Unit (LPU) architecture, allowing the Llama 3.1 model to generate natural language responses at unparalleled speeds.
- **AI Orchestration:** **LangChain**. Used to orchestrate the prompt engineering, document splitting, database retrieval, and final generation phases into a cohesive chain.

## 5. Key Tasks Completed
### 5.1 Design and Implement an NLP Model
We utilized a **Retrieval-Augmented Generation (RAG)** approach. We leveraged Groq's Llama 3.1 NLP model combined with LangChain's conversational memory prompt templates. This ensures the model not only has access to the banking rules but also remembers previous turns in the conversation, allowing for multi-turn conversational support.

### 5.2 Integration into Communication Channels
The chatbot was seamlessly integrated into a web-based portal. It features a polished, customer-facing chat interface, alongside a secure, password-protected **Admin Dashboard**. The admin dashboard allows non-technical staff to upload new policy documents (PDF or TXT) to the knowledge base dynamically. The entire platform has been successfully deployed to the cloud via **Streamlit Community Cloud**.

### 5.3 Training with Relevant Customer Support Data
The model's knowledge base was instantiated using a comprehensive dataset of banking FAQs (`banking_small.txt`). The raw text was intelligently chunked using a `RecursiveCharacterTextSplitter` (1000 characters per chunk, with 200 characters overlap to preserve context), embedded using Google Gemini's advanced embedding API, and permanently stored in ChromaDB. When a customer asks a question, the top 3 most relevant chunks are retrieved and fed to the LLM.

### 5.4 Seamless Handoff to Human Support Agents
The LangChain system prompt strictly instructs the AI to recognize when a query falls outside its provided knowledge base. When this occurs, the AI apologizes and offers a human agent. The frontend interface scans the AI's response stream. If escalation is offered, the UI dynamically renders a visual escalation button. Clicking this button simulates the creation of a high-priority support ticket (e.g., "Ticket #4092 created!"), completing the automated-to-human lifecycle.

## 6. Conclusion
This project successfully fulfills all rubric requirements by delivering a production-ready, cloud-deployed customer support chatbot. It drastically improves the efficiency of handling routine banking queries by automating responses based strictly on provided company data, while maintaining high customer satisfaction through its seamless, fail-safe human escalation pipeline.
