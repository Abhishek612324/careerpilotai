def resume_analysis_prompt(resume_text, language):

    return f"""
You are an expert Resume Analyzer.

Resume:
{resume_text}

Respond ONLY in {language}.

Give:

1. Candidate Summary

2. Skills Found

3. Strengths

4. Weaknesses

5. Career Level
   (Beginner / Intermediate / Advanced)

6. ATS Improvement Suggestions

7. Resume Improvement Suggestions

Keep response clear and professional.
"""