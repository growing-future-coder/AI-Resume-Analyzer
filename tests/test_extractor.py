from types import SimpleNamespace

from app.config import Settings
from app.extractor import extract_resume_data


class FakeOpenAI:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    @staticmethod
    def _create(**kwargs):
        _ = kwargs
        content = (
            '{"full_name": "Jane Doe", "summary": "Data scientist", '
            '"contact": {"email": "jane@example.com"}, '
            '"skills": ["Python", "LLM"], '
            '"experience": [], "education": [], '
            '"certifications": [], "languages": ["English"]}'
        )
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=content))]
        )


def test_extract_resume_data(monkeypatch):
    monkeypatch.setattr("app.extractor.OpenAI", FakeOpenAI)
    settings = Settings(openai_api_key="dummy", model="gpt-4o-mini")

    result = extract_resume_data("Sample resume text", settings)

    assert result.full_name == "Jane Doe"
    assert "Python" in result.skills
    assert result.contact.email == "jane@example.com"
