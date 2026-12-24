import streamlit as st
from loader import load_pdf
from chunker import make_chunks
from search import embed, search
from rag import answer

st.title("📚 Notes se Poochho")

@st.cache_resource(show_spinner="PDF padh rahe hain...")
def prepare(file):
    chunks = make_chunks(load_pdf(file))
    return chunks, embed([c["text"] for c in chunks])

file = st.file_uploader("Apni PDF upload karo", type="pdf")

if file:
    chunks, index = prepare(file)
    if question := st.chat_input("Sawaal poochho"):
        st.chat_message("user").write(question)
        found = search(question, index, chunks)
        st.chat_message("assistant").write(answer(question, found))