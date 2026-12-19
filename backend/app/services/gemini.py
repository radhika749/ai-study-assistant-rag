"""Gemini client construction."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..config import get_settings

if TYPE_CHECKING:
    from google.genai import Client


def get_gemini_client() -> Client:
    """Create a Gemini client, validating the API key only when requested."""
    api_key = get_settings().gemini_api_key
    if api_key is None or not api_key.get_secret_value().strip():
        raise RuntimeError("GEMINI_API_KEY is not set in .env")

    from google import genai

    return genai.Client(api_key=api_key.get_secret_value())
