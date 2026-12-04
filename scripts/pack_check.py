# -*- coding: utf-8 -*-
"""【言之有物】打包前置校验：模拟平台解析规则。

平台解析技能 zip 时会检查 frontmatter。本脚本从 zip 直接读取（而非工作目录），
确保校验的就是要上传的那个包。长度上限采用 meta_check 的从严口径：
- description_zh ≤ 450 字
- description_en ≤ 744 字符
- description   ≤ 1000 字符

用法：
    python scripts/pack_check.py                # 校验 ~/.workbuddy/skills/yan-zhi-you-wu.zip
    python scripts/pack_check.py --zip <路径>   # 校验指定包
    python scripts/pack_check.py --pack         # 先打包再校验
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import zipfile

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_ZIP = os.path.join(os.path.dirname(SKILL_DIR), "yan-zhi-you-wu.zip")

LIMITS = {"description_zh": 450, "description_en": 744, "description": 1000}
REQUIRED_FIELDS = ("name", "display_name", "display_name_en", "description",
                   "description_zh", "description_en", "version", "agent_created")


def pack(src_dir: str, out_zip: str) -> str:
    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(src_dir):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for f in sorted(files):
                if f.endswith(".pyc"):
                    continue
                full = os.path.join(root, f)
                arc = os.path.relpath(full, os.path.dirname(src_dir)).replace(os.sep, "/")
                z.write(full, arc)
    return out_zip


def check(zip_path: str) -> list:
    errors = []
    if not os.path.isfile(zip_path):
        return ["找不到包: " + zip_path]

    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()

        tops = {n.split("/")[0] for n in names if n.strip()}
        if len(tops) != 1:
            errors.append("顶层目录不唯一（应为技能名）: " + str(sorted(tops)))
            return errors
        top = tops.pop()

        skill_path = top + "/SKILL.md"
        if skill_path not in names:
            errors.append("包内缺少 SKILL.md")
            return errors

        sk = z.read(skill_path).decode("utf-8")
        if not sk.startswith("---"):
            errors.append("SKILL.md 缺少 frontmatter")
            return errors
        fm = sk.split("---")[1]

        # 八件套
        for f in REQUIRED_FIELDS:
            if not re.search(r"^" + f + r":[ \t]*\S", fm, re.M):
                errors.append("缺字段 " + f)

        # 长度上限（从严）
        def flen(fname):
            m = re.search(r"^" + fname + r":[ \t]*\"(.*)\"[ \t]*$", fm, re.M)
            return len(m.group(1)) if m else -1

        for fname, limit in LIMITS.items():
            n = flen(fname)
            if n < 0:
                errors.append(fname + " 未正确加引号，无法解析长度")
            elif n > limit:
                errors.append(fname + "：当前 " + str(n) + " 字符，上限 " + str(limit) + " 字符")

        # 描述格式
        for f in ("description", "description_zh", "description_en"):
            m = re.search(r"^" + f + r":[ \t]*(.*)$", fm, re.M)
            if not m:
                continue
            v = m.group(1)
            if ": " in v:
                errors.append(f + " 值内含半角 ': '（会导致 YAML 解析异常）")
            if not (v.startswith('"') and v.endswith('"')):
                errors.append(f + " 未用英文双引号包裹")

        # name 必须 kebab-case（小写字母、数字、连字符）
        m = re.search(r"^name:[ \t]*(.+)$", fm, re.M)
        if m:
            nm = m.group(1).strip().strip('"')
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nm):
                errors.append("name 非 kebab-case（仅小写字母、数字、连字符）: " + nm)

        # SKILL.md 引用的文件必须真实存在
        for rel in sorted(set(re.findall(r"references/([^\s`）)]+\.md)", sk))):
            if top + "/references/" + rel not in names:
                errors.append("SKILL.md 引用了不存在的文件: references/" + rel)
        for rel in sorted(set(re.findall(r"scripts/([\w_]+\.py)", sk))):
            if top + "/scripts/" + rel not in names:
                errors.append("SKILL.md 引用了不存在的脚本: scripts/" + rel)

        # 编译缓存
        for n in names:
            if "__pycache__" in n or n.endswith(".pyc"):
                errors.append("包内含编译缓存: " + n)

    return errors


def main():
    ap = argparse.ArgumentParser(description="打包前置校验")
    ap.add_argument("--zip", dest="zip_path", default=DEFAULT_ZIP)
    ap.add_argument("--pack", action="store_true", help="先重新打包再校验")
    args = ap.parse_args()

    if args.pack:
        zp = pack(SKILL_DIR, args.zip_path)
        print("已打包: " + zp + " (" + str(os.path.getsize(zp)) + " bytes)")

    errors = check(args.zip_path)
    print("=" * 60)
    print("打包前置校验")
    print("=" * 60)
    if errors:
        print("解析会失败：")
        for e in errors:
            print("   -", e)
        return 1
    print("校验通过，可上传：" + args.zip_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
