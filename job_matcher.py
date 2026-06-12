def job_match_prompt(resume_text, language):

    return f"""
    Analyze the following resume:

    {resume_text}

    Respond ONLY in {language}.

    Give:

    1. Top 5 suitable job roles

    2. Why each role is suitable

    3. Missing skills

    4. Salary expectations for a fresher

    """