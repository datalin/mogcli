import json
import subprocess


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def test_mail_ls():
    r = run("mog --agent mail ls")
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert data["ok"] is True
    assert "messages" in data["data"]
