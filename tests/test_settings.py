
import pytest

from config.settings import get_api_key


def test_get_api_key(monkeypatch):
    monkeypatch.setenv(
        "OPENWEATHER_API_KEY",
        "test_api_key"
    )

    assert get_api_key() == "test_api_key"


def test_get_api_key_missing(monkeypatch):
    monkeypatch.delenv(
        "OPENWEATHER_API_KEY",
        raising=False
    )

    with pytest.raises(
        ValueError,
        match="OPENWEATHER_API_KEY"
    ):
        get_api_key()


def test_get_api_key_empty(monkeypatch):
    monkeypatch.setenv(
        "OPENWEATHER_API_KEY",
        ""
    )

    with pytest.raises(ValueError):
        get_api_key()


def test_get_api_key_whitespace(monkeypatch):
    monkeypatch.setenv(
        "OPENWEATHER_API_KEY",
        "   "
    )

    with pytest.raises(ValueError):
        get_api_key()


def test_get_api_key_strips_whitespace(monkeypatch):
    monkeypatch.setenv(
        "OPENWEATHER_API_KEY",
        "  test_api_key  "
    )

    assert get_api_key() == "test_api_key"
