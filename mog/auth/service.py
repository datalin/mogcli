from typing import Dict
from pathlib import Path
import json
import time

import msal

AUTH_DIR = Path.home() / ".mog"
AUTH_STATE_PATH = AUTH_DIR / "auth_state.json"
MSAL_CACHE_PATH = AUTH_DIR / "msal_cache.bin"

import os

# Public Microsoft Graph app (device code)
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


def _load_cache():
    cache = msal.SerializableTokenCache()
    if MSAL_CACHE_PATH.exists():
        cache.deserialize(MSAL_CACHE_PATH.read_text())
    return cache


def _save_cache(cache):
    if cache.has_state_changed:
        AUTH_DIR.mkdir(parents=True, exist_ok=True)
        MSAL_CACHE_PATH.write_text(cache.serialize())


def auth_status() -> Dict:
    if not AUTH_STATE_PATH.exists():
        return {
            "authenticated": False,
            "profile": None,
            "account": None,
            "expires": None,
        }

    data = json.loads(AUTH_STATE_PATH.read_text())
    return {
        "authenticated": data.get("authenticated", False),
        "profile": data.get("profile"),
        "account": data.get("account"),
        "expires": data.get("expires"),
    }


def login(profile: str = "default") -> Dict:
    cache = _load_cache()
    app = msal.PublicClientApplication(CLIENT_ID, token_cache=cache)

    flow = app.initiate_device_flow(scopes=SCOPES)
    if "user_code" not in flow:
        raise RuntimeError("Failed to initiate device flow")

    print(flow["message"], flush=True)

    result = app.acquire_token_by_device_flow(flow)
    if "access_token" not in result:
        raise RuntimeError(f"Login failed: {result}")

    _save_cache(cache)

    expires_at = time.time() + int(result.get("expires_in", 0))

    state = {
        "authenticated": True,
        "profile": profile,
        "account": result.get("id_token_claims", {}).get("preferred_username"),
        "expires": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(expires_at)),
    }

    AUTH_DIR.mkdir(parents=True, exist_ok=True)
    AUTH_STATE_PATH.write_text(json.dumps(state))
    return state


def logout() -> Dict:
    if MSAL_CACHE_PATH.exists():
        MSAL_CACHE_PATH.unlink()
    if AUTH_STATE_PATH.exists():
        AUTH_STATE_PATH.unlink()
    return auth_status()
