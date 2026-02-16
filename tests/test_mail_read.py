import json
import subprocess


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def test_mail_read_first_message():
    # List messages
    r = run("mog --agent mail ls")
    assert r.returncode == 0
    data = json.loads(r.stdout)
    messages = data["data"]["messages"]
    assert len(messages) > 0

    msg_id = messages[0]["id"]

    # Read first message
    r2 = run(f"mog --agent mail read {msg_id}")
    assert r2.returncode == 0
    msg = json.loads(r2.stdout)

    assert msg["ok"] is True
    body = msg["data"]["body"]
    assert isinstance(body, str)
