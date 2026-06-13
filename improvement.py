def improvement_plan_prompt(
    resume_text,
    role,
    language
):

    return f"""
You are an expert Career Coach.

Target Role:
{role}

Resume:
{resume_text}

Respond ONLY in {language}.

Provide:

1. Missing Skills

2. Learning Roadmap

3. Recommended Projects

4. Certifications

5. Interview Preparation Plan

6. 30-Day Improvement Strategy
"""