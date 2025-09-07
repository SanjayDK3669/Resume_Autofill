import re


# Email
EMAIL_PATTERN = r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"

# Phone (10 digits, optional +country code, dashes/spaces)
PHONE_PATTERN = r"(?:\+?\d{1,3})?[\s-]?(?:\d{10}|\d{3}[\s-]?\d{3}[\s-]?\d{4})"

# Education (common degrees + year)
EDUCATION_PATTERN = r"(B\.?Tech|B\.?E\.?|B\.?Sc|M\.?Tech|M\.?Sc|MBA|Ph\.?D|Diploma).*?(?:\d{4})?"

# Experience section headers
EXPERIENCE_SECTION_PATTERN = r"(Work Experience|Experience|Employment History)([\s\S]+?)(Projects|Education|$)"

# Project section headers
PROJECT_SECTION_PATTERN = r"(Projects|Academic Projects|Personal Projects)([\s\S]+?)(Experience|Education|$)"

# compiled regex patterns centralized for reuse
PATTERNS = {
    "email": re.compile(r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}", re.I),
    # phone numbers: allow +country, parentheses, spaces, dashes; pick long digit sequences
    "phone": re.compile(r"(?:\+?\d{1,3}[\s\-\.\(]*)?(?:\(?\d{2,4}\)?[\s\-\.\)]*)?\d{3,4}[\s\-\.\)]*\d{3,4}", re.I),
    # years and common degree keywords
    "degree_keywords": re.compile(r"\b(Bachelor|B\.?Tech|B\.?E|BSc|B\.?Sc|Master|M\.?Tech|MSc|M\.?Sc|MBA|Ph\.?D|Diploma|HSC|SSC|BCA|MCA)\b", re.I),
    # section headers
    "projects_header": re.compile(r"(^|\n)\s*(projects|personal projects|selected projects)\s*[:\-]?", re.I),
    "experience_header": re.compile(r"(^|\n)\s*(experience|work experience|professional experience|employment)\s*[:\-]?", re.I),
    "education_header": re.compile(r"(^|\n)\s*(education|academic qualifications|qualifications)\s*[:\-]?", re.I),
    # date-like ranges
    "date_range": re.compile(r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)?\.?\s*(?:\d{4})\s*(?:[\-–to]{1,3})\s*(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)?\.?\s*(?:\d{4})", re.I),
    "company_hint": re.compile(r"\b(Inc|LLC|Ltd|Limited|Technologies|Solutions|Systems|Company|Corporation|Corp|Pvt|Private)\b", re.I),
    # headings to detect boundaries
    "any_header": re.compile(r"(^|\n)\s*(experience|work experience|projects|education|skills|certifications|contact|about|summary|objective)\s*[:\-]?", re.I)
}
