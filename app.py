import streamlit as st

st.title("📚 RAG AI Tutor")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

query = st.text_input("Ask a question")

if uploaded_file and query:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    answer = rag_pipeline("temp.pdf", query)

    st.write("### Answer:")
    st.write(answer)
