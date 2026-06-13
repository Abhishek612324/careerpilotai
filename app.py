import streamlit as st
from ats import calculate_ats_score
from utils import extract_text
from ollama_helper import ask_ollama

from resume_analyzer import resume_analysis_prompt
from job_matcher import job_match_prompt
from interview import question_prompt
from improvement import improvement_plan_prompt

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🎯",
    layout="wide"
)

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.title("CareerPilot AI")

language = st.sidebar.selectbox(
    "Select Language",
    ["English", "Hindi", "Kannada"]
)

feature = st.sidebar.radio(
    "Choose Feature",
    [
        "ATS Analyzer",
        "Resume Analysis",
        "Job Suggestions",
        "Interview Questions",
        "Mock Interview",
        "Improvement Plan"
    ]
)

# ---------------------------
# TITLE
# ---------------------------
st.title("🎯 CareerPilot AI")
st.write(f"Selected Language: **{language}**")

# =========================================================
# ATS ANALYZER
# =========================================================
if feature == "ATS Analyzer":

    st.header("ATS Resume Analyzer")

    resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if resume is not None:

        resume_text = extract_text(resume)

        score, checks = calculate_ats_score(resume_text)

        st.metric("ATS Score", f"{score}/100")
        st.write(checks)

        st.text_area("Extracted Text", resume_text, height=300)

# =========================================================
# =========================================================
# =========================================================
# =========================================================
# =========================================================
# RESUME ANALYSIS
# =========================================================
elif feature == "Resume Analysis":

    st.header("AI Resume Analysis")

    resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"],
        key="resume_analysis"
    )

    if resume is not None:

        resume_text = extract_text(resume)

        st.subheader("Resume Preview")

        st.text_area(
            "Extracted Resume Text",
            resume_text[:1000],
            height=250
        )

        st.write("Resume Length:", len(resume_text))

        if st.button("Analyze Resume"):

            st.write("Sending to Ollama...")

            result = ask_ollama(
                "Say hello in one sentence"
            )

            st.write("Response received")

            st.subheader("AI Analysis")

            st.write(result)
#=========================================================
# JOB SUGGESTIONS
# =========================================================
elif feature == "Job Suggestions":

    st.header("AI Job Suggestions")

    resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"],
        key="job_suggestions"
    )

    if resume:

        resume_text = extract_text(resume)

        st.write("Resume Length:", len(resume_text))

        if st.button("Suggest Jobs"):

            with st.spinner("Finding jobs..."):

                prompt = job_match_prompt(
                    resume_text[:700],
                    language
                )

                st.write("Prompt Size:", len(prompt))

                result = ask_ollama(prompt)

                st.write(result)
# =========================================================
# INTERVIEW QUESTIONS
# =========================================================
elif feature == "Interview Questions":

    st.header("Interview Questions Generator")

    resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"],
        key="interview_questions"
    )

    role = st.text_input("Target Role")

    if resume and role:

        resume_text = extract_text(resume)

        if st.button("Generate Questions"):

            with st.spinner("Generating Questions..."):

                prompt = question_prompt(
                    role,
                    resume_text[:1500]
                )

                result = ask_ollama(prompt)

                st.write(result)

# =========================================================
# MOCK INTERVIEW
# =========================================================
elif feature == "Mock Interview":

    st.header("AI Mock Interview")

    role = st.text_input("Target Role")

    if role:

        if st.button("Start Mock Interview"):

            prompt = f"""
Act as an interviewer.

Role:
{role}

Ask 10 interview questions one by one.
"""

            result = ask_ollama(prompt)

            st.write(result)
# =========================================================
# IMPROVEMENT PLAN
# =========================================================
elif feature == "Improvement Plan":

    st.header("Improvement Plan")

    resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"],
        key="improvement"
    )

    role = st.text_input("Target Role")

    if resume and role:

        resume_text = extract_text(resume)

        if st.button("Generate Plan"):

            with st.spinner("Generating Roadmap..."):

                prompt = improvement_plan_prompt(
                    resume_text[:1500],
                    role,
                    language
                )

                result = ask_ollama(prompt)

                st.write(result)