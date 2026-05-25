#!/usr/bin/env python3
"""Aggregate prior baoyan destination files without exporting student names."""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterable


SCHOOL_COLUMNS = [
    "推免院校",
    "推免学校",
    "录取院校",
    "录取学校",
    "学校",
    "去向学校",
    "destination_school",
]
COLLEGE_COLUMNS = ["推免学院", "录取学院", "学院", "院系", "培养单位", "destination_college"]
PROGRAM_COLUMNS = ["推免专业", "录取专业", "专业", "方向", "destination_program"]
MAJOR_COLUMNS = ["本科专业", "专业方向", "本科方向", "undergraduate_major", "major"]
NAME_COLUMNS = ["姓名", "学生姓名", "name", "Name"]


def configure_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def pick(row: dict[str, object], candidates: Iterable[str]) -> str:
    lowered = {str(k).strip().lower(): k for k in row.keys()}
    for name in candidates:
        key = lowered.get(name.lower())
        if key is not None:
            value = row.get(key)
            if value is not None and str(value).strip() and str(value).strip().lower() != "nan":
                return str(value).strip()
    return ""


def normalize_school(name: str) -> str:
    replacements = {
        "中科院": "中国科学院",
        "国科大": "中国科学院大学",
        "中国科学技术大学沈阳金属所": "中国科学院金属研究所",
        "中国科学技术大学沈阳金属研究所": "中国科学院金属研究所",
        "中国科学院大学上海硅酸盐研究所": "中国科学院上海硅酸盐研究所",
    }
    for old, new in replacements.items():
        name = name.replace(old, new)
    return name.strip()


def read_rows(path: Path) -> list[dict[str, object]]:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            return list(csv.DictReader(handle))

    if suffix in {".xlsx", ".xls"}:
        try:
            import pandas as pd
        except ImportError as exc:
            raise SystemExit("pandas is required for Excel inputs: pip install pandas openpyxl xlrd") from exc

        frames = []
        excel = pd.ExcelFile(path)
        for sheet in excel.sheet_names:
            frame = pd.read_excel(path, sheet_name=sheet)
            if frame.empty:
                continue
            frames.append(frame)
        if not frames:
            return []
        return pd.concat(frames, ignore_index=True).to_dict("records")

    raise SystemExit(f"Unsupported input type: {path}")


def collect_input_files(inputs: list[str]) -> list[Path]:
    files: list[Path] = []
    for item in inputs:
        path = Path(item)
        if path.is_dir():
            files.extend(sorted(p for p in path.iterdir() if p.suffix.lower() in {".csv", ".xlsx", ".xls"}))
        elif path.exists():
            files.append(path)
        else:
            raise SystemExit(f"Input not found: {path}")
    return files


def aggregate(files: list[Path]) -> tuple[list[dict[str, str]], Counter[str]]:
    groups: dict[tuple[str, str], dict[str, object]] = {}
    warnings: Counter[str] = Counter()

    for path in files:
        for row in read_rows(path):
            school = normalize_school(pick(row, SCHOOL_COLUMNS))
            college = pick(row, COLLEGE_COLUMNS)
            program = pick(row, PROGRAM_COLUMNS)
            major = pick(row, MAJOR_COLUMNS)
            if not school:
                warnings["rows_without_school"] += 1
                continue
            if any(pick(row, [name]) for name in NAME_COLUMNS):
                warnings["names_redacted"] += 1

            key = (school, college)
            bucket = groups.setdefault(
                key,
                {
                    "学校或单位": school,
                    "院系/所": college,
                    "成功人数": 0,
                    "来源文件": set(),
                    "本科方向摘要": Counter(),
                    "推免专业摘要": Counter(),
                },
            )
            bucket["成功人数"] = int(bucket["成功人数"]) + 1
            bucket["来源文件"].add(path.name)
            if major:
                bucket["本科方向摘要"][major] += 1
            if program:
                bucket["推免专业摘要"][program] += 1

    rows = []
    for bucket in groups.values():
        rows.append(
            {
                "学校或单位": str(bucket["学校或单位"]),
                "院系/所": str(bucket["院系/所"]),
                "成功人数": str(bucket["成功人数"]),
                "来源文件": ";".join(sorted(bucket["来源文件"])),
                "本科方向摘要": ";".join(name for name, _ in bucket["本科方向摘要"].most_common(8)),
                "推免专业摘要": ";".join(name for name, _ in bucket["推免专业摘要"].most_common(8)),
            }
        )

    rows.sort(key=lambda item: (-int(item["成功人数"]), item["学校或单位"], item["院系/所"]))
    return rows, warnings


def main() -> int:
    configure_stdout()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", help="CSV/XLS/XLSX files or directories to aggregate")
    parser.add_argument("--output", required=True, help="Output CSV path")
    args = parser.parse_args()

    files = collect_input_files(args.inputs)
    rows, warnings = aggregate(files)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["学校或单位", "院系/所", "成功人数", "来源文件", "本科方向摘要", "推免专业摘要"],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote={output}")
    print(f"groups={len(rows)} files={len(files)} names_redacted={warnings['names_redacted']}")
    if warnings["rows_without_school"]:
        print(f"rows_without_school={warnings['rows_without_school']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
