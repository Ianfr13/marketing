"""Testes do decorator retry_on_transient — D11."""
from __future__ import annotations

import time

import pytest
import requests

from scripts.api._retry import (
    RetryExhausted,
    is_transient_error,
    retry_on_transient,
)


def test_is_transient_5xx() -> None:
    err = requests.exceptions.HTTPError()
    err.response = type("R", (), {"status_code": 503})()
    assert is_transient_error(err) is True


def test_is_transient_429() -> None:
    err = requests.exceptions.HTTPError()
    err.response = type("R", (), {"status_code": 429})()
    assert is_transient_error(err) is True


def test_is_transient_400_not_transient() -> None:
    err = requests.exceptions.HTTPError()
    err.response = type("R", (), {"status_code": 400})()
    assert is_transient_error(err) is False


def test_is_transient_timeout() -> None:
    assert is_transient_error(requests.exceptions.Timeout()) is True


def test_is_transient_connection_error() -> None:
    assert is_transient_error(requests.exceptions.ConnectionError()) is True


def test_is_transient_value_error_false() -> None:
    assert is_transient_error(ValueError("bad payload")) is False


def test_retry_succeeds_after_2_failures() -> None:
    calls = {"n": 0}

    @retry_on_transient(max_attempts=3, base_backoff_s=0.01)
    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise requests.exceptions.Timeout()
        return "ok"

    assert flaky() == "ok"
    assert calls["n"] == 3


def test_retry_exhausted_after_max() -> None:
    @retry_on_transient(max_attempts=3, base_backoff_s=0.01)
    def always_fails() -> None:
        raise requests.exceptions.Timeout()

    with pytest.raises(RetryExhausted):
        always_fails()


def test_retry_non_transient_passthrough() -> None:
    @retry_on_transient(max_attempts=3, base_backoff_s=0.01)
    def bad_payload() -> None:
        raise ValueError("nope")

    with pytest.raises(ValueError):
        bad_payload()


def test_backoff_grows_exponential(monkeypatch: pytest.MonkeyPatch) -> None:
    sleeps: list[float] = []
    monkeypatch.setattr(time, "sleep", sleeps.append)

    @retry_on_transient(max_attempts=4, base_backoff_s=1.0)
    def fails() -> None:
        raise requests.exceptions.Timeout()

    with pytest.raises(RetryExhausted):
        fails()

    assert sleeps == [1.0, 4.0, 16.0]
