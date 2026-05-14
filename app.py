import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="PDF Chatbot")

st.title("PDF Chatbot")

# Load PDF
pdf = PdfReader("data/sample.pdf")

text = ""

for page in pdf.pages:
    extracted = page.extract_text()

    if extracted:
        text += extracted

st.success("PDF Loaded Successfully!")

question = st.text_input("Ask question from PDF")

if question:

    question_lower = question.lower()
    text_lower = text.lower()

    if question_lower in text_lower:

        index = text_lower.find(question_lower)

        start = max(index - 200, 0)
        end = min(index + 500, len(text))

        result = text[start:end]

        st.subheader("Relevant Text From PDF:")

        st.write(result)

    else:
        st.error("Question related content not found in PDF.")