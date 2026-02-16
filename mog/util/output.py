"""
Output helpers.

All command output must flow through this module to ensure
consistent JSON envelopes and agent-mode guarantees.
"""

from typing import Any
import json
import sys
from datetime import datetime, timezone

from mog.util.agent import ctx


class MogError(Exception):
    def __init__(self, code: str, message: str, *, retryable: bool = False):
        super().__init__(message)
        self.code = code
        self.message = message
        self.retryable = retryable


def emit(data: Any) -> None:
    """Emit successful output."""
    context = ctx()

    if context.force_json:
        payload = {
            "ok": True,
            "data": data,
            "_meta": {
                "timestamp": datetime.now(timezone.utc).isoformat(),
            },
        }
        json.dump(payload, sys.stdout, ensure_ascii=False)
        sys.stdout.write("\n")
    else:
        # Human mode: very simple for now
        print(data)


def emit_error(err: MogError) -> None:
    """Emit an error in the standard JSON envelope."""
    payload = {
        "ok": False,
        "error": {
            "code": err.code,
            "message": err.message,
            "retryable": err.retryable,
        },
        "_meta": {
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    }
    json.dump(payload, sys.stderr, ensure_ascii=False)
    sys.stderr.write("\n")
