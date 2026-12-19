"""Tests for application configuration loading."""

from pathlib import Path

import pytest

from backend.app.config import PROJECT_ROOT, Settings


def test_settings_load_dotenv_file(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify settings can load values from a .env file."""
    monkeypatch.delenv("APPLICATION_NAME", raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text("APPLICATION_NAME=Test StudyBuddy\n", encoding="utf-8")

    settings = Settings(_env_file=env_file)

    assert settings.application_name == "Test StudyBuddy"


def test_default_dotenv_path_is_independent_of_working_directory() -> None:
    """Verify the default .env location is anchored at the project root."""
    assert Settings.model_config["env_file"] == PROJECT_ROOT / ".env"
    assert Path(Settings.model_config["env_file"]).is_absolute()
