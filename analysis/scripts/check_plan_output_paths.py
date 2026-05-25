#!/usr/bin/env python3
"""Validate that plan.md output fields include folder/location paths."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "plan.md"
BACKTICK_RE = re.compile(r"`([^`]+)`")


def is_file_like(token: str) -> bool:
    return (
        "." in token.rsplit("/", 1)[-1]
        or token.endswith("/")
        or token.startswith(".")
    )


def has_location(token: str) -> bool:
    return token.startswith("./") or "/" in token


def output_segments(lines: list[str]) -> list[tuple[int, str]]:
    segments: list[tuple[int, str]] = []
    in_phase_table = False
    in_substep_table = False

    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped == "## Phase Status":
            in_phase_table = True
            in_substep_table = False
            continue
        if stripped == "## Substep Status":
            in_substep_table = True
            in_phase_table = False
            continue
        if stripped.startswith("### "):
            in_phase_table = False
            in_substep_table = False

        if line.startswith("Outputs:"):
            segments.append((i, line.removeprefix("Outputs:").strip()))
            continue

        if (in_phase_table or in_substep_table) and line.startswith("|"):
            if line.startswith("|---") or line.startswith("| Phase ") or line.startswith("| Substep "):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) >= 3:
                segments.append((i, cells[2]))

    return segments


def main() -> int:
    if not PLAN.exists():
        print("FAIL: missing plan.md")
        return 1

    lines = PLAN.read_text(encoding="utf-8").splitlines()
    failures: list[str] = []

    for line_no, segment in output_segments(lines):
        for token in BACKTICK_RE.findall(segment):
            if is_file_like(token) and not has_location(token):
                failures.append(
                    f"line {line_no}: output `{token}` lacks folder/location; use `./{token}` or a nested path"
                )

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}")
        return 1

    print("PASS: plan.md output fields include folder/location paths")
    return 0


if __name__ == "__main__":
    sys.exit(main())
