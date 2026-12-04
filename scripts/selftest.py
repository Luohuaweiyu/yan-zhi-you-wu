# -*- coding: utf-8 -*-
"""【言之有物】自检：结构与校验规则回归。

验证：
1. SKILL.md frontmatter 八件套齐全、描述长度合规、无半角 ': '、用双引号。
2. SKILL.md 引用的 references/*.md 与 scripts/*.py 真实存在。
3. 关键方法论锚点在 SKILL.md 中存在。

用法：
    python scripts/selftest.py
退出码：0 = 通过；1 = 有失败项。
"""
from __future__ import annotations

import os
import re
import sys

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_MD = os.path.join(SKILL_DIR, "SKILL.md")

LIMITS = {"description_zh": 450, "description_en": 744, "description": 1000}
REQUIRED_FIELDS = ("name", "display_name", "display_name_en", "description",
                   "description_zh", "description_en", "version", "agent_created")
ANCHORS = ("六层表达法", "七阶段", "分寸", "话术库", "为什么这样说")


def main():
    fails = []
    if not os.path.isfile(SKILL_MD):
        print("缺少 SKILL.md")
        return 1

    sk = open(SKILL_MD, encoding="utf-8").read()
    if not sk.startswith("---"):
        print("SKILL.md 缺少 frontmatter")
        return 1

    fm = sk.split("---")[1]

    for f in REQUIRED_FIELDS:
        if not re.search(r"^" + f + r":[ \t]*\S", fm, re.M):
            fails.append("缺字段 " + f)

    m = re.search(r"^name:[ \t]*(.+)$", fm, re.M)
    if m:
        nm = m.group(1).strip().strip('"')
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nm):
            fails.append("name 非 kebab-case: " + nm)

    for fname, limit in LIMITS.items():
        m = re.search(r"^" + fname + r":[ \t]*\"(.*)\"[ \t]*$", fm, re.M)
        if not m:
            fails.append(fname + " 未正确加引号")
        elif len(m.group(1)) > limit:
            fails.append(fname + " 超长: " + str(len(m.group(1))) + " > " + str(limit))

    for f in ("description", "description_zh", "description_en"):
        m = re.search(r"^" + f + r":[ \t]*(.*)$", fm, re.M)
        if m and ": " in m.group(1):
            fails.append(f + " 值内含半角 ': '")

    # 引用文件存在性
    for rel in sorted(set(re.findall(r"references/([^\s`）)]+\.md)", sk))):
        if not os.path.isfile(os.path.join(SKILL_DIR, "references", rel)):
            fails.append("引用不存在: references/" + rel)
    for rel in sorted(set(re.findall(r"scripts/([\w_]+\.py)", sk))):
        if not os.path.isfile(os.path.join(SKILL_DIR, "scripts", rel)):
            fails.append("引用不存在: scripts/" + rel)

    # 方法论锚点
    for a in ANCHORS:
        if a not in sk:
            fails.append("缺少方法论锚点: " + a)

    print("=" * 60)
    print("自检：言之有物")
    print("=" * 60)
    if fails:
        for f in fails:
            print("  -", f)
        print("结果：有 " + str(len(fails)) + " 项失败")
        return 1
    print("结果：全部通过")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
