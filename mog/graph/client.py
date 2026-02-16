"""
Graph client abstraction (real HTTP).
"""

from typing import Any, Dict
import requests

from mog.graph.errors import auth_required, not_found, rate_limited, upstream_error

GRAPH_BASE = "https://graph.microsoft.com/v1.0"


class GraphClient:
    def __init__(self, token_provider):
        self._token_provider = token_provider

    def _headers(self) -> Dict[str, str]:
        token = self._token_provider.get_access_token()
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

    def _handle_response(self, resp: requests.Response) -> Dict[str, Any]:
        if resp.status_code in (401, 403):
            raise auth_required()
        if resp.status_code == 404:
            raise not_found()
        if resp.status_code == 429:
            raise rate_limited()
        if resp.status_code >= 500:
            raise upstream_error()
        resp.raise_for_status()
        if resp.text:
            return resp.json()
        return {}

    def get(self, path: str, *, params: Dict | None = None) -> Dict[str, Any]:
        url = f"{GRAPH_BASE}{path}"
        resp = requests.get(url, headers=self._headers(), params=params)
        return self._handle_response(resp)

    def post(self, path: str, *, json: Dict | None = None) -> Dict[str, Any]:
        url = f"{GRAPH_BASE}{path}"
        resp = requests.post(url, headers=self._headers(), json=json)
        return self._handle_response(resp)

    def patch(self, path: str, *, json: Dict | None = None) -> Dict[str, Any]:
        url = f"{GRAPH_BASE}{path}"
        resp = requests.patch(url, headers=self._headers(), json=json)
        return self._handle_response(resp)
