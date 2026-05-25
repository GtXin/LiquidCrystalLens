#!/usr/bin/env python3
"""Validate report-facing reference entries and ANA backend fields."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "report.html"
CITATION_INDEX = ROOT / "data" / "processed" / "phase10_citation_index.tsv"


def main() -> int:
    failures: list[str] = []

    html = REPORT.read_text(encoding="utf-8")
    section_match = re.search(r'<section id="references">(.*?)</section>', html, re.S)
    if not section_match:
        print("FAIL: missing report references section")
        return 1

    reference_section = section_match.group(1)
    reference_blocks = re.findall(r'<li id="ref-(\d+)"[^>]*>(.*?)</li>', reference_section, re.S)
    if not reference_blocks:
        failures.append("no reference list items found")

    missing_reference_line_in_html: list[str] = []
    for number, block in reference_blocks:
        if 'class="ana-reference"' not in block:
            missing_reference_line_in_html.append(number)

    if missing_reference_line_in_html:
        failures.append(f"reference items missing formatted reference line: {', '.join(missing_reference_line_in_html[:20])}")
    if "MISSING_FROM_REFERENCES" in reference_section:
        failures.append("reference section contains MISSING_FROM_REFERENCES")
    forbidden_report_metadata = [
        "ANA:",
        "ref-label",
        "内部来源编号",
        "来源标题：",
        "缺失 ANA 字段",
        "类型：",
        "阅读状态：",
        "可信度：",
        "许可：",
        "ref-meta",
        "ana-missing",
    ]
    leaked = [token for token in forbidden_report_metadata if token in reference_section]
    if leaked:
        failures.append("reference section leaks backend metadata: " + ", ".join(leaked))

    if not CITATION_INDEX.exists():
        failures.append(f"missing citation index: {CITATION_INDEX}")
        rows: list[dict[str, str]] = []
        fieldnames: list[str] = []
    else:
        with CITATION_INDEX.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle, delimiter="\t")
            fieldnames = reader.fieldnames or []
            rows = list(reader)

    required_fields = {"ana_reference", "ana_missing_fields", "ana_status", "status"}
    missing_columns = sorted(required_fields - set(fieldnames))
    if missing_columns:
        failures.append(f"citation index missing columns: {', '.join(missing_columns)}")

    if rows and len(rows) != len(reference_blocks):
        failures.append(f"citation index rows={len(rows)} but report references={len(reference_blocks)}")

    bad_rows: list[str] = []
    incomplete_rows = 0
    for row in rows:
        number = row.get("reference_number", "")
        if row.get("status") != "found":
            bad_rows.append(f"{number}: status={row.get('status', '')}")
        if not row.get("ana_reference"):
            bad_rows.append(f"{number}: empty ana_reference")
        if row.get("ana_status") == "incomplete_known_metadata_only":
            incomplete_rows += 1
            if not row.get("ana_missing_fields"):
                bad_rows.append(f"{number}: incomplete ANA row without missing-field list")
    if bad_rows:
        failures.append("bad citation-index ANA rows: " + "; ".join(bad_rows[:20]))

    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1

    print(
        "PASS: ANA reference check ok; "
        f"references={len(reference_blocks)} index_rows={len(rows)} "
        f"incomplete_known_metadata_only={incomplete_rows} report_metadata_leaks=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
