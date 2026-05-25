#!/usr/bin/env python3
"""Validate that every plan.md substep has an inline status block."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "plan.md"
SUBSTEP_RE = re.compile(r"^####\s+\d+\.[a-z]\s+")


def main() -> int:
    if not PLAN.exists():
        print("FAIL: missing plan.md")
        return 1

    lines = PLAN.read_text(encoding="utf-8").splitlines()
    failures: list[str] = []

    for i, line in enumerate(lines):
        if not SUBSTEP_RE.match(line):
            continue

        j = i + 1
        while j < len(lines) and not lines[j].strip():
            j += 1

        expected = ["Status:", "Outputs:", "Remaining blockers:"]
        for offset, label in enumerate(expected):
            idx = j + offset
            if idx >= len(lines) or not lines[idx].startswith(label):
                failures.append(
                    f"line {i + 1}: {line} missing `{label}` directly under heading"
                )
                break

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print("PASS: every H4 substep has Status/Outputs/Remaining blockers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
