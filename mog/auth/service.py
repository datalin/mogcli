from typing import Dict
from pathlib import Path
import json

# Minimal auth state loader (MSAL integration will replace this)

AUTH_STATE_PATH = Path.home() / ".mog" / "auth_state.json"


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


# Temporary helper for development/testing
def _dev_login(profile: str = "default", account: str = "dev@example.com") -> None:
    AUTH_STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    AUTH_STATE_PATH.write_text(
        json.dumps(
            {
                "authenticated": True,
                "profile": profile,
                "account": account,
                "expires": "2099-01-01T00:00:00Z",
            }
        )
    )
