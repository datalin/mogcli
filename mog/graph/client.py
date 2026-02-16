"""
Graph client abstraction.

This is a stub client for now. Real HTTP + MSAL auth will replace internals
without changing the interface.
"""

from typing import Any, Dict


class GraphClient:
    def get(self, path: str, *, params: Dict | None = None) -> Dict[str, Any]:
        raise NotImplementedError

    def post(self, path: str, *, json: Dict | None = None) -> Dict[str, Any]:
        raise NotImplementedError

    def patch(self, path: str, *, json: Dict | None = None) -> Dict[str, Any]:
        raise NotImplementedError
