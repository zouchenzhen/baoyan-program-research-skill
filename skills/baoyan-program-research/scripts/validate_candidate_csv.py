#!/usr/bin/env python3
"""Validate a baoyan candidate CSV for required columns and common evidence gaps."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path


REQUIRED_COLUMNS = [
    "推荐优先级",
    "覆盖类型",
    "城市",
    "单位",
    "院系或培养单位",
    "可报专业方向",
    "匹配度",
    "当前年度通知状态",
    "当前年度官网链接",
    "行动建议",
    "信息核验状态",
]

URL_RE = re.compile(r"^https?://", re.IGNORECASE)


def configure_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def main() -> int:
    configure_stdout()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--allow-missing-official-links", action="store_true")
    args = parser.parse_args()

    path = Path(args.csv_path)
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [name for name in REQUIRED_COLUMNS if name not in (reader.fieldnames or [])]
        if missing:
            print("missing_columns=" + ",".join(missing))
            return 2
        rows = list(reader)

    errors: list[str] = []
    warnings: list[str] = []
    seen: set[tuple[str, str]] = set()

    for index, row in enumerate(rows, start=2):
        key = (row.get("单位", "").strip(), row.get("院系或培养单位", "").strip())
        if key in seen:
            warnings.append(f"row {index}: duplicate unit+college {key[0]} / {key[1]}")
        seen.add(key)

        for column in ["推荐优先级", "单位", "院系或培养单位", "可报专业方向", "行动建议"]:
            if not row.get(column, "").strip():
                errors.append(f"row {index}: empty {column}")

        link = row.get("当前年度官网链接", "").strip()
        status = row.get("当前年度通知状态", "").strip()
        if status.startswith("已发布") or status.endswith("已发布"):
            if not URL_RE.match(link):
                errors.append(f"row {index}: published current-year notice without official URL")
        elif not args.allow_missing_official_links and link and link not in {"待补", "待核验"} and not URL_RE.match(link):
            warnings.append(f"row {index}: suspicious URL value {link}")

        fact_text = " ".join(row.values())
        if "平均薪资" in fact_text and "官网未公开" not in fact_text and "待核验" not in fact_text:
            warnings.append(f"row {index}: salary field may need official-source check")

    print(f"rows={len(rows)} duplicate_keys={len(warnings)} errors={len(errors)}")
    for item in warnings[:30]:
        print("warning: " + item)
    for item in errors[:30]:
        print("error: " + item)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
