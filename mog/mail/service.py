from typing import Dict, List, Optional
from pathlib import Path
from mog.util.output import MogError

# Stubbed mail service (via Graph client seam)


def list_messages() -> Dict[str, List[Dict]]:
    # In future: client.get("/me/messages")
    return {
        "messages": [
            {
                "id": "msg_stub1",
                "from": "alice@example.com",
                "subject": "Q4 Review",
                "received": "2026-02-16T09:12:00Z",
                "unread": True,
                "has_attachments": False,
            }
        ]
    }


def read_message(msg_id: str) -> Dict:
    if not msg_id.startswith("msg_"):
        raise MogError(code="NOT_FOUND", message="Message not found")
    return {
        "id": msg_id,
        "from": "alice@example.com",
        "to": ["alin@example.com"],
        "subject": "Q4 Review",
        "received": "2026-02-16T09:12:00Z",
        "body": "Looks good overall. One concern about margins.",
        "has_attachments": False,
    }


def reply_message(msg_id: str, payload: Optional[Dict]) -> Dict:
    if not msg_id.startswith("msg_"):
        raise MogError(code="NOT_FOUND", message="Message not found")
    body = None
    if payload:
        body = payload.get("body")
    if not body:
        raise MogError(code="INVALID_INPUT", message="Missing body")
    return {
        "status": "draft_created",
        "draft_id": "draft_stub1",
    }


def send_draft(draft_id: str) -> Dict:
    if not draft_id.startswith("draft_"):
        raise MogError(code="NOT_FOUND", message="Draft not found")
    return {
        "status": "sent",
        "draft_id": draft_id,
    }


def attach_file(msg_id: str, path: str) -> Dict:
    if not msg_id.startswith("msg_"):
        raise MogError(code="NOT_FOUND", message="Message not found")
    p = Path(path)
    if not p.exists():
        raise MogError(code="NOT_FOUND", message="Attachment file not found")
    return {
        "status": "attached",
        "message_id": msg_id,
        "file": p.name,
    }
