from pathlib import Path

p = Path("/var/minis/mounts/Minis/projects/deepseek-stack-workflow/deepseek-stack-workflow/scripts/workflow.py")
s = p.read_text()
n = 0


def rep(old, new):
    global s, n
    assert old in s, f"锚点没找到:\n{old[:120]}"
    s = s.replace(old, new, 1)
    n += 1


# 1. 统一期望标题：外部技能自动带（外部skill）
rep(
'''def check_titles(cmd: str, title: str, data: dict | None = None) -> list[str]:''',
'''def expected_route_title(skill: str) -> str:
    """route 的卡片标题，外部技能要带后缀。"""
    base = f"路由到：{skill}"
    if not (REFS / f"{skill}.md").is_file():
        return f"{base}（外部skill）"
    return base


def check_titles(cmd: str, title: str, data: dict | None = None) -> list[str]:''')

# 2. route 校验改用统一函数，报错带做法
rep(
'''    for sub, skill in pairs:
        if sub == "route":
            want = f"路由到：{skill}"
            if not title.startswith(want):
                bad.append(f"route {skill} 的标题应为「{want}」，实际「{title}」")
            elif (REFS / f"{skill}.md").is_file() is False and "外部" not in title:
                bad.append(f"{skill} 是外部技能 → 标题应写「{want}（外部skill）」")
            continue''',
'''    for sub, skill in pairs:
        if sub == "route":
            want = expected_route_title(skill)
            if title != want:
                bad.append(
                    f"route {skill} 的标题写错了：应为「{want}」，实际「{title}」"
                    f"｜做：重新调用一次 route {skill}，标题照上面这句写")
            continue''')

# 3. start / plan 报错带做法
rep(
'''    if re.search(r"workflow\\.py\\s+start", cmd) and title != "创建工作流记录":
        bad.append(f"start 的标题应为「创建工作流记录」，实际「{title}」")
    if re.search(r"workflow\\.py\\s+plan", cmd) and title != "路径规划":
        bad.append(f"plan 的标题应为「路径规划」，实际「{title}」")''',
'''    if re.search(r"workflow\\.py\\s+start", cmd) and title != "创建工作流记录":
        bad.append(f"start 的标题写错了：应为「创建工作流记录」，实际「{title}」"
                   "｜做：下次开轮把标题写成「创建工作流记录」")
    if re.search(r"workflow\\.py\\s+plan", cmd) and title != "路径规划":
        bad.append(f"plan 的标题写错了：应为「路径规划」，实际「{title}」"
                   "｜做：重新调用 plan，标题写「路径规划」")''')

# 4. 同一命令只认最后一次调用：重做后旧的标题错不再追究
rep(
'''def unlogged_commands(data: dict) -> list[str]:''',
'''def last_per_command(items: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """同一命令只保留最后一次调用，重做后旧的标题错误自动失效。"""
    latest: dict[str, tuple[str, str]] = {}
    for cmd, title in items:
        latest[norm_cmd(cmd)] = (cmd, title)
    return list(latest.values())


def unlogged_commands(data: dict) -> list[str]:''')

p.write_text(s)
print(f"替换 {n} 处")
