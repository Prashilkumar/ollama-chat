import streamlit as st
import requests

st.set_page_config(page_title="Ollama Chat", page_icon="🤖")
st.title("Welcome to Chat with Gemma + Ollama (via FastAPI)")

API_URL = "http://api:8000/chat"

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display chat history
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input box
if prompt := st.chat_input("Ask something..."):
    # Add user message to session
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Send request to FastAPI
    try:
        res = requests.post(API_URL, json={"prompt": prompt})
        res.raise_for_status()
        answer = res.json().get("reply", "No reply from server.")
    except requests.exceptions.RequestException as e:
        answer = f"Error: {e}"

    # Add assistant message
    st.session_state["messages"].append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)
