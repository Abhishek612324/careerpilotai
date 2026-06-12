import streamlit as st

from ats import calculate_ats_score
from utils import extract_text
from ollama_helper import ask_ollama
from resume_analyzer import resume_analysis_prompt
from job_matcher import job_match_prompt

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
# RESUME ANALYSIS
# =========================================================
elif feature == "Resume Analysis":

    st.header("AI Resume Analysis")

    resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if resume is not None:

        resume_text = extract_text(resume)

        if st.button("Analyze Resume"):

            st.write("DEBUG: before ollama")

            prompt = resume_analysis_prompt(resume_text[:3000], language)

            result = ask_ollama(prompt)

            st.write("DEBUG: after ollama")

            st.write(result)

# =========================================================
# JOB SUGGESTIONS
# =========================================================
elif feature == "Job Suggestions":

    st.header("AI Job Suggestions")

    resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if resume is not None:

        if st.button("Suggest Jobs"):

            st.write("STEP 1: resume uploaded")

            resume_text = extract_text(resume)

            st.write("STEP 2: text extracted")

            st.write("Resume length:", len(resume_text))

            resume_text = resume_text[:3000]  # prevent freeze

            st.write("STEP 3: sending to Ollama")

            prompt = job_match_prompt(resume_text, language)

            result = ask_ollama(prompt)

            st.write("STEP 4: response received")

            st.write(result)

# =========================================================
# INTERVIEW QUESTIONS
# =========================================================
elif feature == "Interview Questions":

    st.header("Interview Questions Generator")

    resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    role = st.text_input("Enter Target Role")

    if resume is not None and role:

        resume_text = extract_text(resume)

        if st.button("Generate Questions"):

            resume_text = resume_text[:3000]

            prompt = f"""
You are an AI interviewer.

Role: {role}

Resume:
{resume_text}

Generate:
- Technical questions
- HR questions
- Scenario-based questions
"""

            result = ask_ollama(prompt)

            st.write(result)

# =========================================================
# MOCK INTERVIEW
# =========================================================
elif feature == "Mock Interview":

    st.header("AI Mock Interview")

    resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    role = st.text_input("Enter Target Role")

    if resume is not None and role:

        resume_text = extract_text(resume)[:3000]

        if st.button("Start Mock Interview"):

            prompt = f"""
You are an AI interviewer.

Conduct a mock interview for role: {role}

Resume:
{resume_text}

Ask questions and give feedback score (0-100).
"""

            result = ask_ollama(prompt)

            st.write(result)

# =========================================================
# IMPROVEMENT PLAN
# =========================================================
elif feature == "Improvement Plan":

    st.header("Personalized Improvement Plan")

    resume = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    role = st.text_input("Target Role")

    if resume is not None and role:

        resume_text = extract_text(resume)[:3000]

        if st.button("Generate Improvement Plan"):

            prompt = f"""
You are a career coach AI.

Role: {role}

Resume:
{resume_text}

Give:
1. Skill gaps
2. Learning roadmap
3. Projects
4. Interview preparation plan
"""

            result = ask_ollama(prompt)

            st.write(result)