def question_prompt(role, resume_text):

    return f"""
You are an expert interviewer.

Target Role:
{role}

Resume:
{resume_text}

Generate:

1. 5 Technical Questions

2. 5 HR Questions

3. 5 Scenario Based Questions

4. 3 Project Related Questions

Do not provide answers.
"""