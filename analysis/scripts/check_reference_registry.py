#!/usr/bin/env python3
"""Check that references.md exposes the actionable source queue."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
QUEUE = ROOT / "data" / "metadata" / "source_download_queue.tsv"
REFERENCES = ROOT / "references.md"


def fail(message: str) -> int:
    print(f"FAIL: {message}")
    return 1


def main() -> int:
    if not QUEUE.exists():
        return fail(f"missing queue file: {QUEUE.relative_to(ROOT)}")
    if not REFERENCES.exists():
        return fail(f"missing references file: {REFERENCES.relative_to(ROOT)}")

    with QUEUE.open(newline="", encoding="utf-8") as f:
        queue_rows = list(csv.DictReader(f, delimiter="\t"))

    text = REFERENCES.read_text(encoding="utf-8")
    numbers = [int(n) for n in re.findall(r"^### \[(\d+)\]", text, flags=re.M)]
    if not numbers:
        return fail("references.md has no numbered source entries")

    expected_numbers = set(range(1, len(queue_rows) + 1))
    actual_numbers = set(numbers)
    missing = sorted(expected_numbers - actual_numbers)
    extra = sorted(actual_numbers - expected_numbers)
    duplicates = sorted({n for n in numbers if numbers.count(n) > 1})

    errors: list[str] = []
    if len(numbers) < len(queue_rows):
        errors.append(
            f"references.md has {len(numbers)} numbered entries but queue has {len(queue_rows)} rows"
        )
    if missing:
        errors.append(f"missing numbered entries: {missing[:20]}")
    if extra:
        errors.append(f"numbered entries outside queue range: {extra[:20]}")
    if duplicates:
        errors.append(f"duplicate numbered entries: {duplicates[:20]}")

    # The hand-written seed entries may not all contain queue_id, but generated
    # entries beyond the first 15 should expose their queue row explicitly.
    missing_queue_ids: list[str] = []
    for row in queue_rows[15:]:
        source_id = row["id"]
        if f"queue_id: {source_id}" not in text:
            missing_queue_ids.append(source_id)
    if missing_queue_ids:
        errors.append(f"missing queue_id fields for generated entries: {missing_queue_ids[:20]}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print(
        "PASS: references.md exposes "
        f"{len(numbers)} numbered entries for {len(queue_rows)} queued sources"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
