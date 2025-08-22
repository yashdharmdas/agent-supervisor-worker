import subprocess, sys, os, json, pathlib

def test_mock_run():
    repo = pathlib.Path(__file__).parent.parent
    cmd = [sys.executable, str(repo / "main.py"), "--mock", "find automation benefits"]
    out = subprocess.check_output(cmd, text=True)
    assert "MOCK SUMMARY" in out
