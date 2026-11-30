import json, subprocess, re, sys

sid = sys.argv[1] if len(sys.argv) > 1 else "B71AEAD8-0000-0000-0000-000000000000"
r = subprocess.run(["minis-sessions-cli", "messages", "--id", sid, "--tools", "--limit", "300"],
                   capture_output=True, text=True)
d = json.loads(r.stdout)["data"]
msgs = d["messages"]
print(f"消息 {len(msgs)} 条\n")

n = 0
for m in msgs:
    for t in (m.get("tool_calls") or []):
        n += 1
        name = t.get("name")
        try:
            p = json.loads(t.get("input") or "{}")
        except Exception:
            p = {}
        title = p.get("tool_title") or p.get("title") or ""
        cmd = (p.get("command") or "").replace("\n", " ")
        if name == "shell_execute":
            m2 = re.search(r"workflow\.py\s+(\w+)(?:\s+([^\s\"&]+))?", cmd)
            sub = m2.group(1) if m2 else ""
            arg = (m2.group(2) or "")[:14] if m2 else ""
            flag = "WF" if m2 else "SHELL"
            print(f"{n:3d} {flag:5s} {sub:6s} {arg:14s} | {title[:26]:26s} | {cmd[:52]}")
        else:
            print(f"{n:3d} {name:13s} {'':21s} | {title[:26]:26s} | {str(p.get('file_path') or p.get('url') or '')[:40]}")
print(f"\n总调用 {n}")
