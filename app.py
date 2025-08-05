import streamlit as st
from process import processURL, getAnswer

st.set_page_config(page_title="RAG QA", layout="centered")
st.title("📄🔍 RAG App: Ask your Database")

# Initialize session state
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "url_processed" not in st.session_state:
    st.session_state.url_processed = False
if "question_submitted" not in st.session_state:
    st.session_state.question_submitted = False

# --------- Step 1: URL Form ---------
with st.form("url_form"):
    url = st.text_input("Provide URL...")
    submit = st.form_submit_button("Submit")

    if submit and url:
        with st.spinner("🔄 Processing URL..."):
            response, vectorstore = processURL(url)
            if response:
                st.session_state.vectorstore = vectorstore
                st.session_state.url_processed = True
                st.success("✅ Vectorstore ready!")


# --------- Step 2: Question Form ---------
if st.session_state.url_processed and st.session_state.vectorstore:
    with st.form("question_form"):
        question = st.text_input("Ask a question about the webpage")
        ask = st.form_submit_button("Ask")

        if ask and question:
            with st.spinner("🤖 Thinking..."):
                answer = getAnswer(st.session_state.vectorstore, question)
                st.session_state.question_submitted = True
                st.session_state.answer = answer

    # Display after form
    if st.session_state.question_submitted:
        st.write("### 📘 Answer:")
        st.write(st.session_state.answer)
