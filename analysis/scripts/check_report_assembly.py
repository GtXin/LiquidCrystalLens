#!/usr/bin/env python3
"""Check report.html assembly links, image assets, and internal references."""

from __future__ import annotations

import csv
import re
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "report.html"
ASSET_OUT = ROOT / "data" / "processed" / "phase10_asset_manifest.tsv"
LINK_OUT = ROOT / "data" / "processed" / "phase10_link_check.tsv"


class ReportParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.imgs: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: v or "" for k, v in attrs}
        if "id" in data:
            self.ids.add(data["id"])
        if tag == "img":
            self.imgs.append(data)
        if tag == "a":
            self.links.append(data)


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    html = REPORT.read_text(encoding="utf-8")
    parser = ReportParser()
    parser.feed(html)
    parser.close()

    asset_rows: list[dict[str, str]] = []
    failures: list[str] = []
    for idx, img in enumerate(parser.imgs, 1):
        src = img.get("src", "")
        alt = img.get("alt", "")
        path = ROOT / src
        status = "ok" if path.exists() and alt else "missing"
        if status != "ok":
            failures.append(f"image {src} status={status} alt_present={bool(alt)}")
        asset_rows.append(
            {
                "asset_id": f"A10-{idx:03d}",
                "src": src,
                "exists": str(path.exists()),
                "alt_present": str(bool(alt)),
                "used_in_report": "true",
                "status": status,
            }
        )

    link_rows: list[dict[str, str]] = []
    for idx, link in enumerate(parser.links, 1):
        href = link.get("href", "")
        if href.startswith("#"):
            target = href[1:]
            status = "ok" if target in parser.ids else "missing_internal_target"
        elif href:
            status = "external_or_file_not_fetched"
        else:
            status = "missing_href"
        if status.startswith("missing"):
            failures.append(f"link {href} status={status}")
        link_rows.append(
            {
                "link_id": f"L10-{idx:03d}",
                "href": href,
                "text_hint": link.get("title", "")[:120],
                "status": status,
            }
        )

    cite_nums = sorted({int(n) for n in re.findall(r'href="#ref-(\d+)"', html)})
    missing_refs = [num for num in cite_nums if f"ref-{num}" not in parser.ids]
    if missing_refs:
        failures.append(f"missing reference ids for {missing_refs}")

    write_tsv(ASSET_OUT, asset_rows, ["asset_id", "src", "exists", "alt_present", "used_in_report", "status"])
    write_tsv(LINK_OUT, link_rows, ["link_id", "href", "text_hint", "status"])

    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print(f"PASS: report assembly check ok; images={len(parser.imgs)} links={len(parser.links)} internal_refs={len(cite_nums)}")


if __name__ == "__main__":
    main()
