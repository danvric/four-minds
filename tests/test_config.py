import pytest

from four_minds.config import Settings


def test_settings_require_api_key(monkeypatch, tmp_path) -> None:
    monkeypatch.delenv("FOUR_MINDS_API_KEY", raising=False)
    with pytest.raises(ValueError, match="FOUR_MINDS_API_KEY"):
        Settings.from_env(tmp_path)


def test_settings_read_environment(monkeypatch, tmp_path) -> None:
    monkeypatch.setenv("FOUR_MINDS_API_KEY", "test-key")
    monkeypatch.setenv("FOUR_MINDS_MODEL", "test-model")
    settings = Settings.from_env(tmp_path)
    assert settings.api_key == "test-key"
    assert settings.model == "test-model"
