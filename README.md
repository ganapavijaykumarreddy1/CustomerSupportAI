# Global Bank Customer Support AI

**Live Demo:** [https://customersupportai-gvkr.streamlit.app/](https://customersupportai-gvkr.streamlit.app/)

A Production-Ready AI-Powered Customer Support Platform built with Streamlit, Groq (Llama-3), and Google Gemini Embeddings.

## Architecture

- **Frontend/Backend**: Streamlit
- **Vector Database**: ChromaDB (Local)
- **AI Stack**: LangChain, Groq API (Llama 3.1 8B), Google Generative AI (Embeddings)

## Features

- **Retrieval Augmented Generation (RAG)**: Chatbot grounds answers on company documents.
- **Admin Dashboard**: Upload and manage Knowledge Base documents directly from the UI.
- **Seamless Human Escalation**: Automatically offers a hand-off to human support if the AI cannot resolve the query.
- **Lightning Fast Inference**: Powered by Groq's specialized cloud hardware for Llama 3.1.

## Machine Learning & NLP Models Used

This project implements state-of-the-art natural language processing models to understand and respond to customer queries:
- **LLM (Natural Language Processing)**: `llama-3.1-8b-instant` via Groq. Used for intent understanding, conversation management, and generating human-like text responses.
- **Embedding Model (Machine Learning)**: `models/gemini-embedding-2` via Google AI. Used to vectorize the banking support data and train/populate the vector database for the RAG pipeline.

## Installation & Local Development

1. Clone the repository.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it: `.\.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux)
4. Install dependencies: `pip install -r requirements.txt`
5. Create a `.env` file in the root directory and add your API Keys:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key
   GROQ_API_KEY=your_groq_api_key
   ADMIN_PASSWORD=admin123
   ```
6. Run the app: `streamlit run streamlit_app/app.py`

## Deploying to Streamlit Community Cloud

1. Push this repository to GitHub.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and click **New App**.
3. Select your GitHub repository and set the Main file path to `streamlit_app/app.py`.
4. Click **Advanced Settings** and add your Secrets:
   ```toml
   GOOGLE_API_KEY="your_gemini_api_key"
   GROQ_API_KEY="your_groq_api_key"
   ADMIN_PASSWORD="admin123"
   ```
5. Click **Deploy**!

## Project Structure

```text
CustomerSupportAI/
├── streamlit_app/
│   ├── app.py                # Main Customer Chat UI
│   ├── rag.py                # RAG Logic and LangChain
│   └── pages/
│       └── admin.py          # Admin Document Upload UI
├── dummy_data/               # Sample knowledge bases
├── chroma_db/                # Pre-ingested vector database
├── requirements.txt          # Python dependencies
└── README.md
```
