import streamlit as st
from PyPDF2 import PdfReader
from App import chat

st.set_page_config(page_title="AI Resume Checker",layout="centered")
st.title("ATS Resume platform")
st.markdown(
    """
Upload a Job description (JD) and paste your resume text.
The AI will compare both and return:
 - Match Score
 - Strengths & weaknesses
 - Improvement Suggestions

"""
)

def extract_text_from_pdf(file):
    """
    Extract text from uploaded PDF.
    """
    reader = PdfReader(file)
    text= ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

resume_text = st.text_area(" Paste Your Resume Text", height=250)
jd_file = st.file_uploader(" Upload Job Description File (PDF OR TXT)", type=["pdf", "txt"])

jd_text = ""

if jd_file:
    if jd_file.type == "application/pdf":
        jd_text = extract_text_from_pdf(jd_file)
    else:
        jd_text = jd_file.read().decode("utf-8")

if st.button("Compare Resume with JD"):
    if not resume_text.strip() or not jd_text.strip():
        st.warning("Please provide both Resume and Job Description.")
    else:
        with st.spinner("Analyzing with LangChain... please wait ⏳"):
            try:
                result = chat(resume_text, jd_text)
                st.subheader("Match Analysis Result")
                st.write(result)  
            except Exception as e:
                st.error(f"Error: {e}")