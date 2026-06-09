import streamlit as st

import pandas as pd


from utils.pdf_generator import generate_pdf_report
from utils.parser import extract_text_from_pdf
from utils.text_cleaner import clean_resume_text
from utils.jd_matcher import calculate_skill_match
from utils.ollama_analyzer import analyze_resume_with_ollama
from utils.semantic_matcher import calculate_semantic_similarity


# PAGE CONFIG
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# SIDEBAR
with st.sidebar:

    st.title("AI Resume Analyzer")

    st.markdown("---")

    st.write("Built Using:")
    st.write("✔ Python")
    st.write("✔ Streamlit")
    st.write("✔ Ollama")
    st.write("✔ Llama3")
    st.write("✔ NLP")
    st.write("✔ Sentence Transformers")

    st.markdown("---")

    st.info(
        "Upload resume and compare with job description using AI."
    )

# MAIN TITLE
st.title("📄 AI Resume Analyzer")
st.subheader("Powered by Ollama + Llama3")

st.markdown("---")

# TWO COLUMNS
col1, col2 = st.columns(2)

# LEFT COLUMN
with col1:

    uploaded_resume = st.file_uploader(
        "Upload Resume PDF",
        type=["pdf"]
    )

# RIGHT COLUMN
with col2:

    job_description = st.text_area(
        "Paste Job Description",
        height=250
    )

# MAIN PROCESS
if uploaded_resume is not None and job_description:

    st.success("Resume uploaded successfully")

    # EXTRACT TEXT
    extracted_text = extract_text_from_pdf(
        uploaded_resume
    )

    # CLEAN TEXT
    cleaned_text = clean_resume_text(
        extracted_text
    )

    # ATS MATCHING
    results = calculate_skill_match(
        cleaned_text,
        job_description
    )

    st.markdown("---")

    # ATS SCORE
    st.subheader("ATS Match Score")

    ats_score = results["ats_score"]

    st.progress(int(ats_score))

    st.metric(
        label="ATS Score",
        value=f"{ats_score}%"
    )

    # SEMANTIC SCORE
    semantic_score = calculate_semantic_similarity(
        cleaned_text,
        job_description
    )

    st.metric(
        label="Semantic AI Match Score",
          value=f"{round(semantic_score,2)}%"
    )

    st.markdown("---")

    # SKILLS SECTION
    skill_col1, skill_col2 = st.columns(2)

    with skill_col1:

        st.subheader("Matched Skills")

        if results["matched_skills"]:

            for skill in results["matched_skills"]:
                st.success(skill)

        else:
            st.warning("No matched skills found")

    with skill_col2:

        st.subheader("Missing Skills")

        if results["missing_skills"]:

            for skill in results["missing_skills"]:
                st.error(skill)

        else:
            st.success("No missing skills found")

    st.markdown("---")

    # CLEANED RESUME
    with st.expander("View Cleaned Resume Text"):

        st.text_area(
            "Resume Content",
            cleaned_text,
            height=300
        )

    st.markdown("---")

    # AI ANALYSIS BUTTON
if st.button("Generate AI Resume Analysis"):

    with st.spinner("Analyzing Resume using Llama3..."):

        ai_analysis = analyze_resume_with_ollama(
            cleaned_text,
            job_description
        )

    st.subheader("Resume Improvement Suggestions")

    st.write(ai_analysis)

    generate_pdf_report(
        "resume_report.pdf",
        ats_score,
        semantic_score,
        results["matched_skills"],
        results["missing_skills"],
        ai_analysis,
           "Improve resume according to missing skills and quantify project achievements."
    )

    with open("resume_report.pdf", "rb") as pdf_file:

        st.download_button(
            label="📥 Download AI Analysis Report",
            data=pdf_file,
            file_name="AI_Resume_Report.pdf",
            mime="application/pdf"
        )
    st.markdown("---")

    # RESUME IMPROVEMENT BUTTON
    if st.button("Generate Resume Improvement Suggestions"):

        improvement_prompt = f"""
You are an expert Data Scientist recruiter.

Analyze the resume and provide output in the following format:

1. Strengths
2. Weaknesses
3. Missing Technical Skills
4. ATS Improvement Tips
5. Improved Career Objective
6. Improved Project Descriptions
7. Recommended Certifications (Coursera, DeepLearning.AI, TensorFlow, AWS)
8. Top 5 Interview Questions

Keep answers concise and professional.

Resume:
{cleaned_text}

Job Description:
{job_description}
"""

        with st.spinner("Generating Suggestions..."):

            suggestions = analyze_resume_with_ollama(
                improvement_prompt,
                ""
            )

        st.subheader("Resume Improvement Suggestions")

        st.write(suggestions)