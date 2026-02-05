import streamlit as st
import requests

API_URL = "https://rag-backend-2-lva0.onrender.com"

st.set_page_config(
    page_title="RAG PDF Chatbot",
    page_icon="🤖"
)

st.title("🤖 Conversational RAG PDF Chatbot")

# ---------------- UPLOAD ----------------

uploaded_files = st.file_uploader(
    "Upload PDFs",
    type="pdf",
    accept_multiple_files=True
)

if st.button("Process PDFs") and uploaded_files:

    files = [("files", f) for f in uploaded_files]

    res = requests.post(
        f"{API_URL}/upload",
        files=files
    )

    st.success(res.json()["message"])

# ---------------- CHAT ----------------

query = st.text_input("Ask a question")

if st.button("Send") and query:

    res = requests.post(
        f"{API_URL}/chat",
        params={"query": query}
    )

    st.markdown("### 🤖 Answer")
    st.write(res.json()["answer"])

