"""LLM-powered resume information extraction."""

from __future__ import annotations

import json

from openai import OpenAI
from pydantic import ValidationError

from .config import Settings
from .schemas import ResumeData


class ResumeExtractionError(RuntimeError):
    """Raised when extraction or validation fails."""


def extract_resume_data(resume_text: str, settings: Settings) -> ResumeData:
    """Extract structured resume data from raw resume text using OpenAI API.

    The model is instructed to return strict JSON compatible with ResumeData.
    """
    client = OpenAI(api_key=settings.openai_api_key)

    system_prompt = (
        "You are an expert resume parser. Return only valid JSON. "
        "Do not include markdown fences. "
        "If data is missing, use null or empty arrays as appropriate."
    )

    user_prompt = f"""
Parse the following resume text and extract structured fields.
Return JSON with keys:
full_name, summary, contact, skills, experience, education, certifications, languages.

Resume text:
{resume_text}
""".strip()

    try:
        response = client.chat.completions.create(
            model=settings.model,
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
    except Exception as exc:  # noqa: BLE001
        raise ResumeExtractionError(f"调用 OpenAI 接口失败: {exc}") from exc

    content = response.choices[0].message.content if response.choices else None
    if not content:
        raise ResumeExtractionError("模型未返回有效内容。")

    try:
        raw_data = json.loads(content)
        return ResumeData.model_validate(raw_data)
    except (json.JSONDecodeError, ValidationError) as exc:
        raise ResumeExtractionError(f"结构化数据解析失败: {exc}") from exc
