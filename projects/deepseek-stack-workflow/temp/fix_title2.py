from pathlib import Path

p = Path("/var/minis/mounts/Minis/projects/deepseek-stack-workflow/deepseek-stack-workflow/scripts/workflow.py")
s = p.read_text()
n = 0


def rep(old, new):
    global s, n
    assert old in s, f"锚点没找到:\n{old[:120]}"
    s = s.replace(old, new, 1)
    n += 1


rep(
'''            bad.append(f"route 接了重定向或管道，原文没打印：「{seg.strip()[:60]}」")''',
'''            bad.append(f"route 接了重定向或管道，原文没打印：「{seg.strip()[:60]}」"
                       "｜做：去掉 | 和 >，单独跑一次 route <技能名>")''')

rep(
'''        bad.append(f"一次调用跑了 {n_wf} 条 workflow 命令，必须拆成 {n_wf} 次")''',
'''        bad.append(f"一次调用跑了 {n_wf} 条 workflow 命令，必须拆成 {n_wf} 次"
                   "｜做：每个 workflow.py 命令单独发起一次工具调用")''')

p.write_text(s)
print(f"补 {n} 处做法")
