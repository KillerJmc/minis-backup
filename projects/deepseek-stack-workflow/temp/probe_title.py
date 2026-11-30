"""直接调 check_titles，看四种标题错误的报错原文。"""
import sys
sys.path.insert(0, "/var/minis/mounts/Minis/projects/deepseek-stack-workflow/deepseek-stack-workflow/scripts")
import workflow as w

cases = [
    ("cd x && python3 scripts/workflow.py start", "开始"),
    ("cd x && python3 scripts/workflow.py route ds-help", "读路由"),
    ("cd x && python3 scripts/workflow.py route skill-generator", "看规则"),
    ("cd x && python3 scripts/workflow.py plan a b", "计划"),
    # 一次调用读两个技能
    ("python3 scripts/workflow.py route ds-help && python3 scripts/workflow.py route ds-mode", "路由到：ds-help"),
    # 重定向
    ("python3 scripts/workflow.py route ds-help > /dev/null", "路由到：ds-help"),
]

for cmd, title in cases:
    bad = w.check_titles(cmd, title)
    print(f"--- 命令：{cmd.split('workflow.py')[-1].strip()[:40]}")
    print(f"    标题：{title}")
    for b in bad:
        print(f"    → {b}")
    if not bad:
        print("    （无报错）")
