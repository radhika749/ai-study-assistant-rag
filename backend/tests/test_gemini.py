"""Tests for lazy Gemini client configuration."""

import pytest
from fastapi.testclient import TestClient

from backend.app.config import Settings
from backend.app.main import app
from backend.app.services import gemini


def test_missing_api_key_errors_only_when_client_is_requested(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Verify a missing key does not prevent app startup but blocks client use."""
    monkeypatch.setattr(gemini, "get_settings", lambda: Settings(gemini_api_key=None))

    with pytest.raises(RuntimeError, match="^GEMINI_API_KEY is not set in \\.env$"):
        gemini.get_gemini_client()

    assert TestClient(app).get("/health").status_code == 200
