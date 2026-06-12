def question_prompt(
    role,
    resume_text
):

    return f"""

    You are an interviewer.

    Job Role:
    {role}

    Resume:
    {resume_text}

    Generate 5 interview questions.

    """