"""
Graph authentication provider using MSAL.
"""

import msal
from pathlib import Path

import os

CLIENT_ID = os.getenv("MOG_CLIENT_ID")
if not CLIENT_ID:
    raise RuntimeError(
        "MOG_CLIENT_ID not set. "
        "Create an Azure App Registration and export MOG_CLIENT_ID."
    )

SCOPES = [
    "User.Read",
    "Mail.ReadWrite",
    "Files.ReadWrite",
]

AUTH_DIR = Path.home() / ".mog"
MSAL_CACHE_PATH = AUTH_DIR / "msal_cache.bin"


class MsalTokenProvider:
    def __init__(self):
        self._cache = msal.SerializableTokenCache()
        if MSAL_CACHE_PATH.exists():
            self._cache.deserialize(MSAL_CACHE_PATH.read_text())
        self._app = msal.PublicClientApplication(CLIENT_ID, token_cache=self._cache)

    def get_access_token(self) -> str:
        accounts = self._app.get_accounts()
        if not accounts:
            raise RuntimeError("No authenticated account")
        result = self._app.acquire_token_silent(SCOPES, account=accounts[0])
        if not result or "access_token" not in result:
            raise RuntimeError("Failed to acquire access token")
        if self._cache.has_state_changed:
            AUTH_DIR.mkdir(parents=True, exist_ok=True)
            MSAL_CACHE_PATH.write_text(self._cache.serialize())
        return result["access_token"]
