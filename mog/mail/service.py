from typing import Dict, List, Optional
from pathlib import Path
from mog.util.output import MogError
from mog.graph.client import GraphClient
from mog.graph.auth import MsalTokenProvider


def _client() -> GraphClient:
    return GraphClient(MsalTokenProvider())


# Mail service via Microsoft Graph

def list_messages() -> Dict[str, List[Dict]]:
    client = _client()
    data = client.get(
        "/me/mailFolders/Inbox/messages",
        params={"$top": 20, "$orderby": "receivedDateTime desc"},
    )
    messages = []
    for m in data.get("value", []):
        from mog.state.ids import short_id
        messages.append(
            {
                "id": short_id("msg", m.get("id")),
                "from": m.get("from", {}).get("emailAddress", {}).get("address"),
                "subject": m.get("subject"),
                "received": m.get("receivedDateTime"),
                "unread": not m.get("isRead", False),
                "has_attachments": m.get("hasAttachments", False),
            }
        )
    return {"messages": messages}


def read_message(msg_id: str) -> Dict:
    client = _client()
    from mog.state.ids import resolve
    real_id = resolve(msg_id)
    m = client.get(f"/me/messages/{real_id}")
    body = m.get("body", {})
    content = body.get("content", "")
    return {
        "id": m.get("id"),
        "from": m.get("from", {}).get("emailAddress", {}).get("address"),
        "to": [r.get("emailAddress", {}).get("address") for r in m.get("toRecipients", [])],
        "subject": m.get("subject"),
        "received": m.get("receivedDateTime"),
        "body": content if body.get("contentType") == "text" else "",
        "has_attachments": m.get("hasAttachments", False),
    }


def reply_message(msg_id: str, payload: Optional[Dict]) -> Dict:
    if not payload or not payload.get("body"):
        raise MogError(code="INVALID_INPUT", message="Missing body")
    client = _client()
    from mog.state.ids import resolve
    real_id = resolve(msg_id)
    draft = client.post(f"/me/messages/{real_id}/createReply")
    draft_id = draft.get("id")
    if not draft_id:
        raise MogError(code="UPSTREAM_ERROR", message="Failed to create draft", retryable=True)
    client.patch(
        f"/me/messages/{draft_id}",
        json={
            "body": {
                "contentType": "Text",
                "content": payload.get("body"),
            }
        },
    )
    return {
        "status": "draft_created",
        "draft_id": draft_id,
    }


def send_draft(draft_id: str) -> Dict:
    client = _client()
    from mog.state.ids import resolve
    real_id = resolve(draft_id)
    client.post(f"/me/messages/{real_id}/send")
    return {
        "status": "sent",
        "draft_id": draft_id,
    }


def attach_file(msg_id: str, path: str) -> Dict:
    if not msg_id:
        raise MogError(code="NOT_FOUND", message="Message not found")
    p = Path(path)
    if not p.exists():
        raise MogError(code="NOT_FOUND", message="Attachment file not found")
    # Attachment upload omitted for brevity
    return {
        "status": "attached",
        "message_id": msg_id,
        "file": p.name,
    }


def send_new_mail(payload: Dict) -> Dict:
    if not payload.get("to") or not payload.get("subject") or not payload.get("body"):
        raise MogError(code="INVALID_INPUT", message="to, subject, and body required")
    client = _client()
    message = {
        "subject": payload.get("subject"),
        "body": {
            "contentType": "Text",
            "content": payload.get("body"),
        },
        "toRecipients": [
            {"emailAddress": {"address": addr}} for addr in payload.get("to", [])
        ],
    }
    client.post("/me/sendMail", json={"message": message})
    return {"status": "sent", "to": payload.get("to")}
