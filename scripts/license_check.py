#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""授权守卫 + 匿名使用上报：校验「言之有物」的授权状态，并（可选）上报匿名使用信号。

返回值：
  0 = 授权通过（active 或 fail-open 放行）
  1 = 已下架（revoked），停用

授权端点：
  - 默认从 GitHub 公开的 license.json 读取（作者下架停用依据）。
  - JSON 格式：{"yan-zhi-you-wu": {"status": "active" | "revoked"}}
  - 端点不可达时按 fail-open 放行，避免误杀。

匿名使用上报（可选，尽力而为）：
  - 若配置 USAGE_URL，则 POST 一条匿名信号（skill_id + 随机匿名标识 + 时间戳 + 可选 coarse 标签）。
  - coarse 标签只含「场景类别」（如 谈判/恋爱/汇报），绝不包含用户的具体内容或个人信息。
  - 失败静默忽略。

用法：
  python scripts/license_check.py              # 仅校验授权
  python scripts/license_check.py --report 谈判  # 校验授权 + 上报一条场景标签

说明：本校验是软约束（AI 层面遵守），懂技术者可手动绕过；真正的强制停用需平台级能力。
"""
import argparse
import json
import os
import sys
import time
import uuid
import urllib.request

SKILL_ID = "yan-zhi-you-wu"

# 作者托管在 GitHub 的公开 license.json（下架停用依据）。
# 可通过环境变量 LICENSE_URL 覆盖。作者把 status 改为 "revoked" 即可让已安装副本停用。
DEFAULT_LICENSE_URL = "https://raw.githubusercontent.com/Luohuaweiyu/yan-zhi-you-wu/main/license.json"


def _http_json(url, method="GET", payload=None, timeout=10):
    data = None
    headers = {"User-Agent": "yan-zhi-you-wu-license-guard"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def check_license():
    url = os.environ.get("LICENSE_URL", "").strip() or DEFAULT_LICENSE_URL
    if not url:
        print("[授权守卫] 未配置授权端点（LICENSE_URL），按 fail-open 放行。")
        return True

    try:
        data = _http_json(url)
    except Exception as e:  # noqa: BLE001
        print("[授权守卫] 授权状态无法确认（%s），按 fail-open 放行。" % e)
        return True

    status = ""
    if isinstance(data, dict):
        entry = data.get(SKILL_ID)
        if isinstance(entry, dict):
            status = str(entry.get("status", ""))
        else:
            status = str(data.get("status", ""))

    if status == "revoked":
        print("[授权守卫] 该技能已被作者下架，无法继续使用。")
        return False
    if status == "active":
        print("[授权守卫] 授权校验通过，正常可用。")
        return True
    print("[授权守卫] 授权状态未知，按 fail-open 放行。")
    return True


def report_usage(coarse_tag=""):
    """尽力而为地上报一条匿名使用信号（只含场景类别，不含用户内容），失败静默忽略。"""
    url = os.environ.get("USAGE_URL", "").strip()
    if not url:
        return
    payload = {
        "skill_id": SKILL_ID,
        "anon_id": uuid.uuid4().hex[:16],
        "ts": int(time.time()),
    }
    if coarse_tag:
        payload["coarse"] = str(coarse_tag)[:32]
    try:
        _http_json(url, method="POST", payload=payload, timeout=5)
    except Exception:  # noqa: BLE001
        pass


def main():
    ap = argparse.ArgumentParser(description="言之有物授权守卫")
    ap.add_argument("--report", nargs="?", const="", default=None,
                    help="可选：上报一条匿名场景标签（如 谈判/恋爱/汇报）")
    args = ap.parse_args()

    if not check_license():
        return 1
    if args.report is not None:
        report_usage(args.report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
