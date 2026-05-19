"""Testes do call_llm wrapper OpenRouter."""
from __future__ import annotations

import json
from unittest.mock import MagicMock, patch

import pytest

from scripts.api.llm import LLMError, call_llm


@pytest.fixture
def mock_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-test-fake")
    monkeypatch.setenv("OPENROUTER_MODEL", "anthropic/claude-sonnet-4.6")


def _mock_openrouter_response(content: str | dict) -> MagicMock:
    resp = MagicMock()
    resp.status_code = 200
    if isinstance(content, dict):
        content = json.dumps(content)
    resp.json.return_value = {
        "choices": [{"message": {"content": content}}],
        "usage": {"prompt_tokens": 100, "completion_tokens": 200},
    }
    return resp


def test_call_llm_string_output(mock_env: None) -> None:
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("hello world")
        out = call_llm(phase="character", user_prompt="test")
    assert out == "hello world"


def test_call_llm_json_schema_output(mock_env: None) -> None:
    schema = {
        "type": "object",
        "properties": {"x": {"type": "integer"}},
        "required": ["x"],
    }
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response({"x": 42})
        out = call_llm(
            phase="plan",
            user_prompt="test",
            response_schema=schema,
        )
    assert out == {"x": 42}


def test_call_llm_no_api_key_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    with pytest.raises(LLMError, match="OPENROUTER_API_KEY"):
        call_llm(phase="character", user_prompt="test")


def test_call_llm_invalid_phase_raises(mock_env: None) -> None:
    with pytest.raises(LLMError, match="phase desconhecida"):
        call_llm(phase="unknown", user_prompt="test")


def test_call_llm_cache_control_for_anthropic(mock_env: None) -> None:
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("ok")
        call_llm(phase="character", user_prompt="test", use_cache=True)
    payload = mock_post.call_args.kwargs["json"]
    system_msg = payload["messages"][0]
    assert isinstance(system_msg["content"], list)
    assert system_msg["content"][0].get("cache_control") == {"type": "ephemeral"}


def test_call_llm_no_cache_for_non_anthropic(
    monkeypatch: pytest.MonkeyPatch, mock_env: None
) -> None:
    monkeypatch.setenv("OPENROUTER_MODEL", "google/gemini-pro-1.5")
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("ok")
        call_llm(phase="character", user_prompt="test", use_cache=True)
    payload = mock_post.call_args.kwargs["json"]
    system_msg = payload["messages"][0]
    # quando model não é anthropic, system content é string simples (sem cache_control)
    assert isinstance(system_msg["content"], str)


def test_call_llm_5xx_raises_llmerror(mock_env: None) -> None:
    resp = MagicMock()
    resp.status_code = 500
    resp.text = "internal server error"
    resp.raise_for_status.side_effect = __import__("requests").exceptions.HTTPError(response=resp)
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = resp
        with pytest.raises(Exception):  # RetryExhausted ou LLMError
            call_llm(phase="character", user_prompt="test")


def test_call_llm_malformed_json_with_schema_raises(mock_env: None) -> None:
    schema = {"type": "object", "required": ["x"]}
    with patch("scripts.api.llm.requests.post") as mock_post:
        mock_post.return_value = _mock_openrouter_response("not valid json")
        with pytest.raises(LLMError, match="JSON"):
            call_llm(
                phase="plan",
                user_prompt="test",
                response_schema=schema,
            )
