#!/usr/bin/env python3
"""Link report.html bracket citations and create formatted reference entries."""

from __future__ import annotations

import csv
import html
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "report.html"
REFERENCES = ROOT / "references.md"
OUT = ROOT / "data" / "processed" / "phase10_citation_index.tsv"


def parse_reference_entries(text: str) -> dict[int, dict[str, str]]:
    entries: dict[int, dict[str, str]] = {}
    matches = list(re.finditer(r"^### \[(\d+)\] (.+)$", text, re.M))
    for idx, match in enumerate(matches):
        num = int(match.group(1))
        title = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        block = text[start:end]
        entry = {"reference_number": str(num), "title": title}
        contents = re.search(r"^contents:\s*(.+)$", block, re.M)
        entry["contents"] = contents.group(1).strip() if contents else ""
        fields = [
            "url",
            "access_date",
            "source_type",
            "language",
            "queue_id",
            "read_status",
            "local_snapshot",
            "credibility_note",
            "license_note",
            "author",
            "authors",
            "publication_date",
            "published",
            "year",
            "date",
            "container",
            "journal",
            "publisher",
            "venue",
            "doi",
        ]
        for field in fields:
            found = re.search(rf"^- {field}: (.+)$", block, re.M)
            entry[field] = found.group(1).strip() if found else ""
        entries[num] = entry
    return entries


def html_escape(value: str) -> str:
    return html.escape(value or "", quote=True)


def strip_existing_citation_links(report: str) -> str:
    patterns = [
        r'<a class="cite" href="references\.md" title="见 references\.md 第(\d+)条">\[(\d+)\]</a>',
        r'<a class="cite" href="#ref-(\d+)" title="见本页参考文献第(\d+)条">\[(\d+)\]</a>',
    ]
    for pattern in patterns:
        report = re.sub(pattern, lambda m: f"[{m.group(1)}]", report)
    return report


def replace_references_section(report: str, section_html: str) -> str:
    pattern = re.compile(r'\n    <section id="references">.*?\n    </section>', re.S)
    if pattern.search(report):
        return pattern.sub("\n" + section_html, report)
    return report.replace("\n  </main>", "\n" + section_html + "\n  </main>")


def first_value(entry: dict[str, str], fields: list[str]) -> str:
    for field in fields:
        value = entry.get(field, "").strip()
        if value:
            return value
    return ""


def sentence(value: str) -> str:
    value = value.strip()
    if not value:
        return ""
    return value if value.endswith((".", "。")) else f"{value}."


def build_ana_reference(entry: dict[str, str]) -> tuple[str, str, str]:
    """Build the report-facing ANA line from known metadata only.

    The project has not provided a full external ANA style specification, so the
    backend keeps ANA tracking fields while report-facing output omits a literal
    ANA prefix and never invents author, date, venue, or publisher metadata.
    """

    title = entry.get("title", "MISSING_FROM_REFERENCES")
    author = first_value(entry, ["author", "authors"])
    publication_date = first_value(entry, ["publication_date", "published", "year", "date"])
    container = first_value(entry, ["container", "journal", "publisher", "venue"])
    doi = entry.get("doi", "")
    url = entry.get("url", "")
    access_date = entry.get("access_date", "")

    missing = []
    parts = []
    if author:
        parts.append(sentence(author))
    else:
        missing.append("author")

    parts.append(sentence(title))

    if container:
        parts.append(sentence(container))
    else:
        missing.append("container/publisher/venue")

    if publication_date:
        parts.append(sentence(publication_date))
    else:
        missing.append("publication date")

    if doi:
        parts.append(sentence(f"doi:{doi}"))
    if url:
        parts.append(sentence(f"Available at: {url}"))
    else:
        missing.append("URL")
    if access_date:
        parts.append(sentence(f"Accessed {access_date}"))
    else:
        missing.append("access date")

    ana_reference = " ".join(part for part in parts if part)
    ana_missing_fields = "; ".join(missing)
    ana_status = "complete" if not missing else "incomplete_known_metadata_only"
    return ana_reference, ana_missing_fields, ana_status


def build_reference_section(used: list[int], entries: dict[int, dict[str, str]]) -> str:
    full_count = len(entries)
    lines = [
        '    <section id="references">',
        "      <h2>参考文献</h2>",
        f"      <p>本节列出正文实际使用的 {len(used)} 条引用。完整 {full_count} 条来源队列仍以 <code>references.md</code> 为准；未读、受阻或仅预览的来源不能单独支撑中心结论。</p>",
        "      <p>正文内部编号只用于后台追踪；本节面向读者只保留整理后的引用行、URL 和访问日期，不显示格式标签、缺字段、阅读状态、可信度分层或许可说明。</p>",
        '      <ol class="reference-list">',
    ]
    for num in used:
        entry = entries.get(num, {})
        url = html_escape(entry.get("url", ""))
        ana_reference, ana_missing_fields, _ = build_ana_reference(entry)
        lines.append(f'        <li id="ref-{num}" value="{num}">')
        lines.append(f'          <p class="ana-reference">{html_escape(ana_reference)}</p>')
        if url:
            lines.append(f'          <p><a href="{url}">{url}</a></p>')
        lines.append("        </li>")
    lines.extend(["      </ol>", "    </section>"])
    return "\n".join(lines)


def main() -> None:
    report = REPORT.read_text(encoding="utf-8")
    refs = REFERENCES.read_text(encoding="utf-8")
    entries = parse_reference_entries(refs)

    # Make the script idempotent and avoid collecting citations from the
    # generated references section itself.
    report = strip_existing_citation_links(report)
    report_without_refs = re.sub(r'\n    <section id="references">.*?\n    </section>', "", report, flags=re.S)

    used: set[int] = set()
    for start, end in re.findall(r"\[(\d+)\]\s*-\s*\[(\d+)\]", report_without_refs):
        lo, hi = sorted((int(start), int(end)))
        used.update(range(lo, hi + 1))

    def repl(match: re.Match[str]) -> str:
        num = int(match.group(1))
        used.add(num)
        return f'<a class="cite" href="#ref-{num}" title="见本页参考文献第{num}条">[{num}]</a>'

    report_without_refs = re.sub(r"\[(\d+)\]", repl, report_without_refs)
    used_sorted = sorted(used)
    reference_section = build_reference_section(used_sorted, entries)
    report = replace_references_section(report_without_refs, reference_section)
    REPORT.write_text(report, encoding="utf-8")

    rows = []
    for num in used_sorted:
        entry = entries.get(num, {})
        ana_reference, ana_missing_fields, ana_status = build_ana_reference(entry)
        rows.append(
            {
                "reference_number": str(num),
                "title": entry.get("title", "MISSING_FROM_REFERENCES"),
                "report_link_target": f"#ref-{num}",
                "source_url": entry.get("url", ""),
                "source_type": entry.get("source_type", ""),
                "read_status": entry.get("read_status", ""),
                "ana_reference": ana_reference,
                "ana_missing_fields": ana_missing_fields,
                "ana_status": ana_status,
                "status": "found" if num in entries else "missing",
            }
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "reference_number",
                "title",
                "report_link_target",
                "source_url",
                "source_type",
                "read_status",
                "ana_reference",
                "ana_missing_fields",
                "ana_status",
                "status",
            ],
            delimiter="\t",
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(rows)
    missing = [r for r in rows if r["status"] == "missing"]
    if missing:
        raise SystemExit(f"Missing reference entries: {missing}")
    print(f"Linked {len(used)} unique report citations.")


if __name__ == "__main__":
    main()
