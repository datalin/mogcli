import json
import subprocess


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def test_agent_mode_always_json():
    r = run("mog --agent mail ls")
    assert r.returncode == 0
    # Must be valid JSON
    json.loads(r.stdout)


def test_agent_mode_no_human_text():
    r = run("mog --agent auth status")
    assert r.returncode == 0
    assert "Opinionated" not in r.stdout
