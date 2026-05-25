#!/usr/bin/env python3
"""Scan a repository or artifact folder for common privacy leaks before publishing."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", "node_modules", ".venv", "venv"}
TEXT_SUFFIXES = {
    ".md",
    ".txt",
    ".csv",
    ".json",
    ".yaml",
    ".yml",
    ".py",
    ".ps1",
    ".toml",
    ".gitignore",
}
PATTERNS = {
    "private_windows_path": re.compile(r"[A-Z]:\\(?:Users|OneDrive|小宝|codex_|application|ZZU_course)", re.IGNORECASE),
    "phone_cn": re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)"),
    "email": re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
    "student_id_like": re.compile(r"(?<!\d)\d{10,14}(?!\d)"),
    "github_token": re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    "api_key_hint": re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{12,}"),
}
ALLOWLIST = {
    "https://www.apache.org/licenses/",
    "security@example.com",
}


def configure_stdout() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def should_scan(path: Path) -> bool:
    if path.name in {".gitignore"}:
        return True
    return path.suffix.lower() in TEXT_SUFFIXES


def iter_files(root: Path):
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and should_scan(path):
            yield path


def main() -> int:
    configure_stdout()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    args = parser.parse_args()
    root = Path(args.path)
    findings = []

    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            findings.append((path, 0, "read_error", str(exc)))
            continue
        for line_no, line in enumerate(text.splitlines(), start=1):
            if any(item in line for item in ALLOWLIST):
                continue
            for name, pattern in PATTERNS.items():
                if pattern.search(line):
                    findings.append((path, line_no, name, line.strip()[:160]))

    for path, line_no, name, excerpt in findings[:80]:
        print(f"{path}:{line_no}: {name}: {excerpt}")
    print(f"findings={len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
