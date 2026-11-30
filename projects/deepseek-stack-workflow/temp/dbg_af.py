import json, os, subprocess, sys, tempfile
from pathlib import Path

tmp = Path(tempfile.mkdtemp())
stub = tmp / "s.json"
stub.write_text(json.dumps({"total": 0, "commands": [], "texts": [], "calls": [],
                            "session_id": "S-1", "last_user_msg_id": "M-1"}))
env = dict(os.environ, WORKFLOW_STATE_DIR=str(tmp), WORKFLOW_SESSION_STUB=str(stub))

def wf(*a):
    return subprocess.run([sys.executable, "scripts/workflow.py", *a],
                          capture_output=True, text=True, env=env)

for step in (("start",), ("route", "ds-help"), ("route", "ds-mode"), ("plan", "x")):
    r = wf(*step)
    print(step[0], r.returncode, r.stderr.strip()[:80])

r = wf("run", "exit 7", "--allow-fail")
print("rc =", r.returncode)
print("OUT =", r.stdout[-200:])
print("ERR =", r.stderr[-200:])
