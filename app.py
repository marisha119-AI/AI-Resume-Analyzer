# ------------------ IMPORTS ------------------
import streamlit as st
import pdfplumber
import nltk
from nltk.corpus import stopwords
import re

# ------------------ NLTK DOWNLOAD ------------------
nltk.download("stopwords")

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Resume Analyzer", layout="centered")

# ------------------ TITLE ------------------
st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and paste the job description to check matching score.")

# ------------------ FUNCTIONS ------------------

def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    return text

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z ]", " ", text)  # remove symbols/numbers
    words = text.split()
    stop_words = set(stopwords.words("english"))
    filtered_words = [w for w in words if w not in stop_words]
    return set(filtered_words)

def calculate_match(resume_words, job_words):
    if len(job_words) == 0:
        return 0, set()
    matched = resume_words.intersection(job_words)
    match_percentage = (len(matched) / len(job_words)) * 100
    return round(match_percentage, 2), matched

# ------------------ UI INPUTS ------------------

resume_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
job_description = st.text_area("Paste Job Description")

# ------------------ BUTTON ACTION ------------------

if st.button("Analyze Resume"):

    if resume_file is None:
        st.error("❌ Please upload your resume PDF.")

    elif job_description.strip() == "":
        st.error("❌ Please paste the job description.")

    else:
        resume_text = extract_text_from_pdf(resume_file)

        if resume_text.strip() == "":
            st.error("❌ Unable to read text from the resume PDF.")

        else:
            resume_words = clean_text(resume_text)
            job_words = clean_text(job_description)

            match_percent, matched_skills = calculate_match(resume_words, job_words)

            st.success(f"✅ Resume Match Score: {match_percent}%")

            st.subheader("✔ Matched Skills")
            st.write(", ".join(sorted(matched_skills)) if matched_skills else "No matching skills found.")

            st.subheader("❌ Missing Skills")
            missing_skills = job_words - resume_words
            st.write(", ".join(sorted(missing_skills)) if missing_skills else "No missing skills 🎉")
# ------------------ END OF FILE ------------------