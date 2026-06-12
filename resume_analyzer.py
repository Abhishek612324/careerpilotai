def resume_analysis_prompt(resume_text, language):

    return f"""
    Analyze this resume.

    Resume:
    {resume_text}

    IMPORTANT:
    Respond ONLY in {language} language.

    Give:

    1. Candidate Summary

    2. Skills Found

    3. Strong Areas

    4. Weak Areas

    5. Career Level
       (Beginner / Intermediate / Advanced)

    """