# config.py
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
MAX_CONTENT_LENGTH = 5 * 1024 * 1024  # 5MB

def allowed_file(filename):
    from pathlib import Path
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS
