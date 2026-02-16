import json
import os
import subprocess
import pytest


def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


@pytest.mark.skipif(
    not os.getenv("MOG_TEST_EXCEL_FILE"),
    reason="Excel test file not configured"
)
def test_excel_get_read_only():
    file = os.getenv("MOG_TEST_EXCEL_FILE")
    rng = os.getenv("MOG_TEST_EXCEL_RANGE", "Sheet1!A1:A1")

    r = run(f"mog --agent excel get {file} {rng}")
    assert r.returncode == 0, r.stderr

    data = json.loads(r.stdout)
    assert data["ok"] is True
    assert "values" in data["data"]