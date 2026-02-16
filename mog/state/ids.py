"""
Short ID mapping for agent-friendly identifiers.

Maps long Graph IDs to short, stable IDs like msg_ab12cd.
Stored on disk so IDs remain stable across runs.
"""

from __future__ import annotations
import json
import hashlib
from pathlib import Path
from typing import Dict

STATE_DIR = Path.home() / ".mog"
IDS_PATH = STATE_DIR / "ids.json"


def _load() -> Dict[str, str]:
    if IDS_PATH.exists():
        return json.loads(IDS_PATH.read_text())
    return {}


def _save(m: Dict[str, str]) -> None:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    IDS_PATH.write_text(json.dumps(m, indent=2))


def short_id(kind: str, long_id: str) -> str:
    """Return a stable short id for a given long id."""
    m = _load()
    if long_id in m:
        return m[long_id]
    h = hashlib.sha1(long_id.encode()).hexdigest()[:6]
    sid = f"{kind}_{h}"
    m[long_id] = sid
    _save(m)
    return sid


def resolve(long_or_short: str) -> str:
    """Resolve a short id back to the long id if known."""
    m = _load()
    inv = {v: k for k, v in m.items()}
    return inv.get(long_or_short, long_or_short)
