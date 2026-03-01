"""Command-line entrypoint for AI Resume Analyzer."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .config import Settings
from .extractor import ResumeExtractionError, extract_resume_data
from .pdf_parser import PDFParseError, extract_text_from_pdf


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ai-resume-analyzer",
        description="Parse PDF resumes and output structured JSON via OpenAI.",
    )
    parser.add_argument("pdf_path", help="Path to the input PDF resume")
    parser.add_argument(
        "--output",
        "-o",
        help="Optional output JSON file path. If omitted, prints to stdout.",
    )
    return parser


def run() -> int:
    parser = build_parser()
    args = parser.parse_args()

    try:
        settings = Settings.from_env()
        resume_text = extract_text_from_pdf(args.pdf_path)
        structured = extract_resume_data(resume_text, settings)
    except (ValueError, FileNotFoundError, PDFParseError, ResumeExtractionError) as exc:
        print(f"错误: {exc}")
        return 1

    payload = json.dumps(structured.model_dump(), ensure_ascii=False, indent=2)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(payload, encoding="utf-8")
        print(f"提取完成，结果已保存至: {out_path}")
    else:
        print(payload)

    return 0


if __name__ == "__main__":
    raise SystemExit(run())
