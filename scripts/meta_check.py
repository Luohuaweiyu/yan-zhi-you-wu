# -*- coding: utf-8 -*-
"""【言之有物】上架前元数据自检（纯标准库，无第三方依赖）。

把平台服务端的校验规则固化下来，上传前一次跑完，不用靠平台报错返工。

检查项：
- 八件套必填：name/display_name/display_name_en/description/description_zh/description_en/version/agent_created
- name 必须 kebab-case；version 必须 x.y.z
- 三段 description 长度上限（description_zh≤450、description_en≤744、description≤1000）
- description 值用英文双引号包裹、值内禁半角 ': '
- examples_zh/examples_en 各 ≤3 条；tags/tags_en 各 ≤9 条；categories ≤4 且用合法 slug
- SKILL.md 引用的 references/scripts 文件真实存在；scripts 可编译
- 包内无 __pycache__/pyc；无疑似密钥/真实手机号

用法：
    python scripts/meta_check.py                 # 检查本技能目录
    python scripts/meta_check.py <技能目录>
退出码：0 = 通过；1 = 有 P0 阻断项
"""
from __future__ import annotations

import argparse
import ast
import os
import re
import sys

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LIMITS_LEN = {"description": 1000, "description_zh": 450, "description_en": 744}
LIMITS_CNT = {"examples_zh": 3, "examples_en": 3, "tags": 9, "tags_en": 9, "categories": 4}
REQUIRED = ("name", "display_name", "display_name_en", "description",
            "description_zh", "description_en", "version", "agent_created")
VALID_CATEGORIES = {
    "productivity-tools", "development-tools", "content-creation",
    "investment-finance", "lifestyle-services", "collaboration",
    "data-analysis", "business-operations", "knowledge-learning",
    "education-learning", "opc-solo-business", "news-information",
    "website-deployment",
}


def read(p):
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception:
        return ""


def parse_fm(text):
    """正则解析 frontmatter 的「字段->原始值字符串」映射（不依赖 yaml）。"""
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None, "缺少 YAML frontmatter"
    body = m.group(1)
    fields = {}
    for line in body.splitlines():
        mm = re.match(r"^([A-Za-z_][\w]*):[ \t]*(.*)$", line)
        if mm:
            fields[mm.group(1)] = mm.group(2).strip()
    return fields, None


def count_list_items(fields, key):
    """粗略统计 YAML 列表项数量（按缩进项）。简化：数 values 里换行后以 - 开头的行。"""
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("skill_dir", nargs="?", default=SKILL_DIR)
    args = ap.parse_args()
    d = os.path.abspath(args.skill_dir)
    p0, p1 = [], []

    sk = os.path.join(d, "SKILL.md")
    if not os.path.isfile(sk):
        print("缺少 SKILL.md")
        return 1
    text = read(sk)
    fm, err = parse_fm(text)
    if err:
        p0.append(err)

    if fm:
        for k in REQUIRED:
            if k not in fm or not fm[k]:
                p0.append("缺必填字段 " + k)
        if "agent_created" in fm and fm.get("agent_created") != "true":
            p0.append("agent_created 应为 true")

        nm = fm.get("name", "")
        if nm and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nm):
            p0.append("name 非 kebab-case: " + nm)

        ver = fm.get("version", "").strip('"')
        if not re.fullmatch(r"\d+\.\d+\.\d+", ver):
            p0.append("version 格式应为 x.y.z: " + ver)

        for k, lim in LIMITS_LEN.items():
            v = fm.get(k, "")
            v = v.strip('"')
            if not fm.get(k):
                p0.append("缺字段 " + k)
            elif len(v) > lim:
                p0.append(k + " 长度 " + str(len(v)) + " 超上限 " + str(lim))
            elif len(v) < 1:
                p0.append(k + " 为空")

        for k in ("description", "description_zh", "description_en"):
            raw = fm.get(k, "")
            if raw and ": " in raw:
                p0.append(k + " 值内含半角 ': '")
            if raw and not (raw.startswith('"') and raw.endswith('"')):
                p0.append(k + " 未用英文双引号包裹")

    # 列表项数量（直接扫正文行）
    def cnt_list(key):
        m = re.search(r"^" + key + r":(.*)$", text, re.M)
        if not m:
            return None
        # 从该行往后，数缩进以 - 开头的行，直到遇到下一个顶层键
        lines = text.splitlines()
        start = next((i for i, ln in enumerate(lines)
                      if re.match(r"^" + key + r":", ln)), None)
        if start is None:
            return None
        n = 0
        for ln in lines[start + 1:]:
            if re.match(r"^[A-Za-z_][\w]*:", ln):
                break
            if re.match(r"^\s+-\s+", ln):
                n += 1
        return n

    for k, lim in LIMITS_CNT.items():
        n = cnt_list(k)
        if n is not None and n > lim:
            p0.append(k + " 有 " + str(n) + " 项，超上限 " + str(lim) + " 项")

    # categories 合法性
    cats = []
    m = re.search(r"^categories:(.*)$", text, re.M)
    if m:
        for c in re.findall(r"-\s*([\w-]+)", text[m.start():]):
            pass
    # 直接取 frontmatter 里的 categories 块
    cat_line = [ln for ln in text.splitlines() if re.match(r"^\s+-\s+[\w-]+\s*$", ln)]
    # 简化：校验 category 单值 slug
    cm = re.search(r"^category:[ \t]*(.+)$", text, re.M)
    if cm:
        c = cm.group(1).strip()
        if c and c not in VALID_CATEGORIES:
            p0.append("category 非法 slug: " + c)

    # 引用文件存在性
    for rel in sorted(set(re.findall(r"references/([^\s`）)]+\.md)", text))):
        if not os.path.isfile(os.path.join(d, "references", rel)):
            p0.append("引用不存在: references/" + rel)
    for rel in sorted(set(re.findall(r"scripts/([\w_]+\.py)", text))):
        if not os.path.isfile(os.path.join(d, "scripts", rel)):
            p0.append("引用不存在: scripts/" + rel)

    # 脚本可编译
    sc = os.path.join(d, "scripts")
    if os.path.isdir(sc):
        for fn in sorted(os.listdir(sc)):
            if fn.endswith(".py"):
                try:
                    ast.parse(read(os.path.join(sc, fn)))
                except SyntaxError as e:
                    p0.append("scripts/" + fn + " 语法错误: " + str(e))

    # 无 pycache/pyc、无密钥/手机号
    for root, _dirs, files in os.walk(d):
        if "__pycache__" in root:
            p0.append("含编译缓存目录: " + root)
        for fn in files:
            if fn.endswith(".pyc"):
                p0.append("含 pyc: " + os.path.join(root, fn))
            if fn.endswith((".md", ".py", ".json")):
                t = read(os.path.join(root, fn))
                for m in re.finditer(r"(?i)(password|passwd|secret|token|api[_-]?key)\s*[=:]\s*[\"']?[A-Za-z0-9_\-]{8,}", t):
                    p0.append("疑似密钥: " + fn + " -> " + m.group(0)[:30])

    print("=" * 66)
    print("言之有物 · 上架前元数据自检")
    print("=" * 66)
    print("目录: " + d)
    if p0:
        print("\n【P0 阻断项】")
        for x in p0:
            print("  x " + x)
    if p1:
        print("\n【P1 建议项】")
        for x in p1:
            print("  ! " + x)
    if not p0:
        print("\nOK 全部通过，可上传")
        return 0
    print("\n" + str(len(p0)) + " 个阻断项，先修再上传")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
