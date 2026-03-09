import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="RAG Assistant", page_icon="📚", layout="wide")

st.title("📚 RAG Assistant")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User input
question = st.chat_input("Ask something about your documents...")

if question:

    st.session_state.messages.append({"role": "user", "content": question})

    st.chat_message("user").write(question)

    with st.spinner("Thinking..."):

        response = requests.post(
            f"{API_URL}/ask",
            json={
                "session_id": "user1",
                "question": question
            }
        )

        answer = response.json().get("answer", "No response")

    st.chat_message("assistant").write(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})


# Sidebar Upload
st.sidebar.title("Upload Document")

file = st.sidebar.file_uploader(
    "Upload PDF / TXT",
    type=["pdf", "txt"]
)

if file:

    files = {"file": file}

    with st.sidebar.spinner("Uploading..."):

        response = requests.post(
            f"{API_URL}/upload",
            files=files
        )

    st.sidebar.success("Document uploaded successfully!")

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()