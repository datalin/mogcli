"""
Graph error translation.

Maps upstream Graph failures to MogError.
"""

from mog.util.output import MogError


def auth_required() -> MogError:
    return MogError(code="AUTH_REQUIRED", message="Authentication required", retryable=True)


def not_found() -> MogError:
    return MogError(code="NOT_FOUND", message="Resource not found")


def rate_limited() -> MogError:
    return MogError(code="RATE_LIMITED", message="Rate limited", retryable=True)


def upstream_error() -> MogError:
    return MogError(code="UPSTREAM_ERROR", message="Upstream service error", retryable=True)
