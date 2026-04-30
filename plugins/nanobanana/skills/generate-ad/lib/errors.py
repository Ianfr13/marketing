"""Typed errors for Foundation libs.

Every error carries enough context to be actionable from a stack trace alone.
"""
from __future__ import annotations


class FoundationError(Exception):
    """Base class for all Foundation typed errors."""


class ConventionViolation(FoundationError):
    def __init__(self, kind: str, value: str, reason: str):
        self.kind = kind
        self.value = value
        self.reason = reason
        super().__init__(f"{kind} invalid ({reason}): {value!r}")


class PipelineStateCorrupted(FoundationError):
    pass


class LockTimeout(FoundationError):
    """Raised when acquiring a transaction flock takes longer than the configured timeout."""


class PipelineStateInvariantViolated(FoundationError):
    pass


class PipelineStateVersionMismatch(FoundationError):
    def __init__(self, found: str, expected: str):
        self.found = found
        self.expected = expected
        super().__init__(f"pipeline_version mismatch: found {found!r}, expected {expected!r}")


class ContextHashRequired(FoundationError):
    pass


class BudgetExceeded(FoundationError):
    def __init__(self, provider: str, used: str, cap: str):
        self.provider = provider
        self.used = used
        self.cap = cap
        super().__init__(f"budget exceeded for {provider}: used={used}, cap={cap}")


class CircuitBreakerOpen(FoundationError):
    def __init__(self, provider: str, opened_at: str, retries_until: str):
        self.provider = provider
        self.opened_at = opened_at
        self.retries_until = retries_until
        super().__init__(f"circuit breaker open for {provider} until {retries_until}")


class OrchestrationError(FoundationError):
    """Raised when orchestration phase encounters unrecoverable error.

    Examples:
      - placement has no aspect_ratio intersection with format schema
      - format schema missing for declared formato
      - cell_id collision detected during consolidation
    """
