def job_match_prompt(resume_text, language):

    return f"""
Analyze the following resume:

{resume_text}

Respond ONLY in {language}.

Give:

1. Top 5 suitable job roles

2. Why each role matches the candidate

3. Missing skills

4. Expected salary for fresher

5. Recommended certifications

6. Career growth opportunities
"""