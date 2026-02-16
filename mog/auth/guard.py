"""
Authentication guard helpers.

Used by commands that require an authenticated profile.
"""

from mog.util.output import MogError
from mog.auth.service import auth_status


def require_auth() -> None:
    status = auth_status()
    if not status.get("authenticated"):
        raise MogError(
            code="AUTH_REQUIRED",
            message="Authentication required",
            retryable=True,
        )
