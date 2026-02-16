import json
import subprocess


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def test_auth_status_json():
    r = run("mog --agent auth status")
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert "ok" in data
    assert "data" in data
