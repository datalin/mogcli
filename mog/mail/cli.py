import json
import sys
import typer
from mog.util.output import emit, emit_error, MogError
from mog.auth.guard import require_auth
from mog.mail.service import (
    list_messages,
    read_message,
    reply_message,
    send_draft,
    attach_file,
    send_new_mail,
)

app = typer.Typer()

@app.command("ls")
def ls():
    try:
        require_auth()
        emit(list_messages())
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)


@app.command("read")
def read(msg_id: str):
    try:
        require_auth()
        emit(read_message(msg_id))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)


@app.command("reply")
def reply(msg_id: str):
    try:
        require_auth()
        payload = None
        if not sys.stdin.isatty():
            raw = sys.stdin.read().strip()
            if raw:
                payload = json.loads(raw)
        emit(reply_message(msg_id, payload))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)


@app.command("draft-send")
def draft_send(draft_id: str):
    try:
        require_auth()
        emit(send_draft(draft_id))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)


@app.command("attach")
def attach(msg_id: str, path: str):
    try:
        require_auth()
        emit(attach_file(msg_id, path))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)


@app.command("send")
def send():
    """Send a new email. Requires JSON stdin."""
    try:
        require_auth()
        if sys.stdin.isatty():
            raise MogError(code="INVALID_INPUT", message="JSON stdin required")
        raw = sys.stdin.read().strip()
        if not raw:
            raise MogError(code="INVALID_INPUT", message="JSON stdin required")
        payload = json.loads(raw)
        emit(send_new_mail(payload))
    except MogError as e:
        emit_error(e)
        raise typer.Exit(code=1)
