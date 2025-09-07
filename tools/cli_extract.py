"""
Small CLI to test parser from command line.

Usage:
    python tools/cli_extract.py path/to/file.pdf
    python tools/cli_extract.py --text "Raw resume text..."
"""
import argparse
import json
import os
from parser.resume_parser import parse_resume_text

def main():
    p = argparse.ArgumentParser()
    p.add_argument("input", help="file path, or use --text")
    p.add_argument("--text", action="store_true", help="interpret input as raw text")
    args = p.parse_args()

    if args.text:
        parsed = parse_resume_text(args.input, is_file=False)
    else:
        if not os.path.exists(args.input):
            print("File not found:", args.input)
            return
        parsed = parse_resume_text(args.input, is_file=True)
    print(json.dumps(parsed, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
