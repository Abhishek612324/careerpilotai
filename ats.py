import re

def calculate_ats_score(text):

    score = 0
    checks = {}

    text = text.lower()

    # Email
    if re.search(r'\S+@\S+\.\S+', text):
        score += 10
        checks["Email"] = "Found"
    else:
        checks["Email"] = "Missing"

    # Phone
    if re.search(r'\d{10}', text):
        score += 10
        checks["Phone"] = "Found"
    else:
        checks["Phone"] = "Missing"

    # Education
    if "education" in text:
        score += 15
        checks["Education"] = "Found"
    else:
        checks["Education"] = "Missing"

    # Skills
    if "skills" in text or "skill" in text:
        score += 15
        checks["Skills"] = "Found"
    else:
        checks["Skills"] = "Missing"

    # Projects
    if "project" in text:
        score += 20
        checks["Projects"] = "Found"
    else:
        checks["Projects"] = "Missing"

    # Experience
    if "internship" in text or "experience" in text:
        score += 15
        checks["Experience"] = "Found"
    else:
        checks["Experience"] = "Missing"

    # Keywords
    keywords = [
        "python",
        "sql",
        "machine learning",
        "ai",
        "data analysis"
    ]

    keyword_score = 0

    for keyword in keywords:
        if keyword in text:
            keyword_score += 3

    score += keyword_score

    score = min(score, 100)

    return score, checks