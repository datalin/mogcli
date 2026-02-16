import json
import os
import subprocess
import pytest


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def test_auth_required_error_is_structured():
    # Force unauth by running in a subshell without cache if possible
    r = run("mog --agent excel get NonExistent.xlsx Sheet1!A1")
    # Either AUTH_REQUIRED or NOT_FOUND depending on auth state; both must be structured
    assert r.returncode != 0
    data = json.loads(r.stderr)
    assert data.get("ok") is False
    assert "error" in data
    assert "code" in data["error"]


def test_excel_set_requires_values_payload():
    r = run("mog --agent excel set Any.xlsx Sheet1!A1")
    assert r.returncode != 0
    data = json.loads(r.stderr)
    assert data["error"]["code"] == "INVALID_INPUT"


def test_excel_set_dry_run_no_mutation():
    r = run("mog --agent --dry-run excel set Any.xlsx Sheet1!A1")
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert data["ok"] is True
    assert "would_update" in data["data"]


@pytest.mark.skipif(
    not os.getenv("MOG_TEST_MESSAGE_ID"),
    reason="Message ID not configured for mutation tests",
)
def test_mail_reply_requires_body():
    msg_id = os.getenv("MOG_TEST_MESSAGE_ID")
    r = run(f"mog --agent mail reply {msg_id}")
    assert r.returncode != 0
    data = json.loads(r.stderr)
    assert data["error"]["code"] == "INVALID_INPUT"
