# server/routes.py
from flask import Blueprint, request, jsonify, render_template
from werkzeug.utils import secure_filename
import os
from config import UPLOAD_FOLDER, allowed_file
from parser.text_extractor import extract_text
from parser.resume_parser import parse_resume

bp = Blueprint("routes", __name__)

@bp.route("/")
def index():
    return render_template("index.html")

@bp.route("/api/parse", methods=["POST"])
def parse():
    if "resume" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["resume"]

    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Invalid file type"}), 400

    filename = secure_filename(file.filename)
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(file_path)

    try:
        text = extract_text(file_path)
        parsed = parse_resume(text)
        return jsonify(parsed)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
