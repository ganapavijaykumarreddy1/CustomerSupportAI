import streamlit as st
import os
from dotenv import load_dotenv
import sys

# Add parent directory to path to import rag
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from rag import ingest_document

# Load backend configuration
load_dotenv()

st.set_page_config(page_title="Admin Panel - Global Bank", page_icon="⚙️", layout="centered")

st.title("⚙️ Admin Dashboard")

# Simple password protection
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")
password_input = st.text_input("Enter Admin Password", type="password")

if password_input != ADMIN_PASSWORD:
    if password_input:
        st.error("Incorrect Password")
    st.stop()

st.success("Authenticated as Admin")
st.markdown("Use this panel to manage the AI configuration and knowledge base. **This page should be hidden from end-users.**")

st.header("Configuration")
provider = st.selectbox("Select AI Provider", ["Groq", "Google Gemini"])

# Securely load API key from backend environment
if provider == "Groq":
    api_key = os.environ.get("GROQ_API_KEY")
elif provider == "Google Gemini":
    api_key = os.environ.get("GOOGLE_API_KEY")
    
if not api_key:
    st.error(f"⚠️ {provider} API Key is missing in .env file.")
else:
    st.success(f"{provider} Engine Connected")

st.divider()

st.header("Knowledge Base")
st.markdown("Upload PDFs or Text files containing company policies, product details, or FAQs. The AI will use these documents to answer customer questions.")
uploaded_files = st.file_uploader("Upload Documents (PDF/TXT)", accept_multiple_files=True, type=['pdf', 'txt'])

if st.button("Ingest Documents"):
    if not api_key:
        st.error("Please configure the API Key in the .env file first.")
    elif not uploaded_files:
        st.warning("Please upload at least one document.")
    else:
        with st.spinner("Processing documents..."):
            total_chunks = 0
            for file in uploaded_files:
                try:
                    chunks = ingest_document(file, file.name, file.type, provider, api_key)
                    total_chunks += chunks
                    st.success(f"Ingested {file.name} ({chunks} chunks)")
                except Exception as e:
                    st.error(f"Error ingesting {file.name}: {e}")
            st.success(f"Successfully added {total_chunks} total chunks to knowledge base! The AI will now use this context.")
