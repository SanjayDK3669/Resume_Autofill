# parser/resume_parser.py
import re
from parser.regex_patterns import (
    EMAIL_PATTERN, PHONE_PATTERN,
    EDUCATION_PATTERN, EXPERIENCE_SECTION_PATTERN, PROJECT_SECTION_PATTERN
)

def parse_resume(text: str):
    # Email
    email_match = re.search(EMAIL_PATTERN, text)
    email = email_match.group(0) if email_match else None

    # Phone
    phone_match = re.search(PHONE_PATTERN, text)
    phone = phone_match.group(0) if phone_match else None

    # Education (all matches)
    education = re.findall(EDUCATION_PATTERN, text, flags=re.IGNORECASE)

    # Experience section (extract block of text)
    exp_match = re.search(EXPERIENCE_SECTION_PATTERN, text, flags=re.IGNORECASE)
    work_experience = []
    if exp_match:
        exp_text = exp_match.group(2).strip()
        work_experience = [line.strip() for line in exp_text.split("\n") if line.strip()]

    # Project section (extract block of text)
    proj_match = re.search(PROJECT_SECTION_PATTERN, text, flags=re.IGNORECASE)
    projects = []
    if proj_match:
        proj_text = proj_match.group(2).strip()
        projects = [line.strip() for line in proj_text.split("\n") if line.strip()]

    # Heuristic for Name → first line (not containing "resume" or "curriculum vitae")
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    name = None
    if lines:
        for line in lines[:5]:  # check top 5 lines
            if not re.search(r"(resume|curriculum vitae)", line, flags=re.IGNORECASE):
                if len(line.split()) <= 4:  # usually short
                    name = line
                    break

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "education": education,
        "projects": projects,
        "work_experience": work_experience,
        "raw_text": text[:800]  # return snippet only
    }
