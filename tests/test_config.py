from app.config import Settings


def test_settings_from_env(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_MODEL", "gpt-4o-mini")

    settings = Settings.from_env()

    assert settings.openai_api_key == "test-key"
    assert settings.model == "gpt-4o-mini"
