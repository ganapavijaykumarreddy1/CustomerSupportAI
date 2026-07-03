import streamlit as st
import os
from dotenv import load_dotenv
from rag import generate_rag_response

# Load backend configuration
load_dotenv()

st.set_page_config(page_title="Global Bank Support AI", page_icon="🏦", layout="centered")

# Custom CSS for a better UI POV
st.markdown("""
<style>
    .stChatFloatingInputContainer {
        padding-bottom: 20px;
    }
    .stChatMessage {
        border-radius: 10px;
        padding: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🏦 Global Bank Support AI")
st.markdown("Welcome to Global Bank! I'm your AI support agent. How can I assist you today?")

# Sidebar for customer (non-admin)
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2830/2830284.png", width=100)
    st.header("About")
    st.write("We are here to help you 24/7. Ask us anything about our banking products, policies, or your account.")
    st.divider()
    st.caption("© 2026 Global Bank Corporation")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state["messages"] = [{"role": "assistant", "content": "Hello! I am your AI Support Assistant. How can I help you today?"}]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    # Use Groq by default for the customer POV
    provider = "Groq"
    api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        st.error("⚠️ Support system is currently offline. Please try again later.")
        st.stop()

    with st.chat_message("assistant"):
        with st.spinner("Agent is typing..."):
            try:
                response = generate_rag_response(prompt, provider, api_key, st.session_state.messages)
                st.write(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Escalation Mechanism: If the bot mentions a human agent, provide an escalation button
                if "human agent" in response.lower() or "human support" in response.lower():
                    st.warning("Would you like me to escalate this issue to a human support agent?")
                    if st.button("Connect to Human Support", key=f"escalate_{len(st.session_state.messages)}"):
                        st.success("Ticket #4092 created! A human support representative will contact you via email shortly.")
            except Exception as e:
                import traceback
                traceback.print_exc()
                st.error(f"Sorry, I encountered an error: {e}")
