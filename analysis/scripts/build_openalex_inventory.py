#!/usr/bin/env python3
"""Build a 1997-present candidate source inventory for liquid crystal lenses.

The script intentionally creates candidates, not vetted references. Each row
must still be opened/read before it can support a report claim.
"""

from __future__ import annotations

import csv
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
QUEUE_PATH = ROOT / "data/metadata/source_download_queue.tsv"
INVENTORY_PATH = ROOT / "data/metadata/source_inventory_1997_present.tsv"
JSON_PATH = ROOT / "data/metadata/source_inventory_1997_present.json"

FROM_DATE = "1997-01-01"
TO_DATE = "2026-05-23"
TARGET_QUEUE_SIZE = 150

TITLE_SEARCHES = [
    '"liquid crystal lens"',
    "liquid crystal lenses",
    "liquid-crystal lens",
    "liquid crystal microlens",
    "liquid crystal microlenses",
    "liquid crystal Fresnel lens",
    "liquid crystal diffractive lens",
    "Pancharatnam Berry liquid crystal lens",
    "geometric phase liquid crystal lens",
    "blue phase liquid crystal lens",
    "adaptive liquid crystal lens",
    "tunable liquid crystal lens",
    "varifocal liquid crystal lens",
    "large aperture liquid crystal lens",
    "liquid crystal lens array",
    "liquid crystal lens AR VR",
    "liquid crystal lens display",
    "liquid crystal lens imaging",
    "liquid crystal lens camera",
    "liquid crystal lens electrode",
    "liquid crystal lens response time",
    "liquid crystal lens optical power",
]


def openalex_page(title_search: str, page: int = 1) -> dict:
    params = {
        "filter": (
            f'title.search:{title_search},'
            f"from_publication_date:{FROM_DATE},to_publication_date:{TO_DATE}"
        ),
        "per-page": "200",
        "page": str(page),
        "sort": "publication_date:desc",
    }
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def is_relevant_title(title: str) -> bool:
    t = title.lower().replace("-", " ")
    has_lc = "liquid crystal" in t or "liquid crystalline" in t
    has_lens = any(
        token in t
        for token in [
            " lens",
            " lenses",
            "microlens",
            "fresnel",
            "varifocal",
            "focus tunable",
            "tunable focus",
        ]
    )
    return has_lc and has_lens


def classify_section(title: str) -> str:
    t = title.lower()
    if any(x in t for x in ["ar", "vr", "near-eye", "display", "camera", "imaging", "projection", "holographic"]):
        return "productization"
    if any(x in t for x in ["electrode", "response", "aberration", "aperture", "fresnel", "microlens", "blue phase"]):
        return "technology"
    if "review" in t:
        return "technology"
    return "technology"


def source_type(work: dict) -> str:
    work_type = work.get("type") or "work"
    if work_type == "article":
        return "paper"
    return work_type


def best_url(work: dict) -> str:
    doi = work.get("doi")
    if doi:
        return doi
    location = work.get("primary_location") or {}
    landing = location.get("landing_page_url")
    if landing:
        return landing
    return work.get("id", "")


def venue_name(work: dict) -> str:
    location = work.get("primary_location") or {}
    source = location.get("source") or {}
    return source.get("display_name") or ""


def authors(work: dict) -> str:
    names = []
    for item in work.get("authorships", [])[:8]:
        author = item.get("author") or {}
        name = author.get("display_name")
        if name:
            names.append(name)
    if len(work.get("authorships", [])) > 8:
        names.append("et al.")
    return "; ".join(names)


def collect_openalex_candidates() -> list[dict]:
    seen = set()
    rows = []
    for query in TITLE_SEARCHES:
        try:
            data = openalex_page(query)
        except Exception as exc:
            print(f"WARN query failed: {query}: {exc}")
            continue
        for work in data.get("results", []):
            title = (work.get("display_name") or "").strip()
            year = work.get("publication_year")
            if not title or not year or year < 1997:
                continue
            if not is_relevant_title(title):
                continue
            key = (work.get("doi") or f"{year}:{title.lower()}").strip()
            if key in seen:
                continue
            seen.add(key)
            rows.append(
                {
                    "title": title,
                    "year": year,
                    "authors": authors(work),
                    "url": best_url(work),
                    "source_type": source_type(work),
                    "venue": venue_name(work),
                    "section": classify_section(title),
                    "source_index": "OpenAlex",
                    "openalex_id": work.get("id", ""),
                    "download_status": "not_downloaded",
                    "read_status": "not_read",
                    "notes": "OpenAlex candidate; must open/read before use.",
                }
            )
        time.sleep(0.15)
    rows.sort(key=lambda row: (row["year"], row["title"]), reverse=True)
    return rows


def read_existing_queue() -> tuple[list[str], list[dict]]:
    if not QUEUE_PATH.exists():
        return [], []
    with QUEUE_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return list(reader.fieldnames or []), list(reader)


def write_queue(fieldnames: list[str], rows: list[dict]) -> None:
    with QUEUE_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def next_source_id(rows: list[dict]) -> int:
    max_id = 0
    for row in rows:
        value = row.get("id", "")
        if value.startswith("S") and value[1:].isdigit():
            max_id = max(max_id, int(value[1:]))
    return max_id + 1


def expand_queue(candidates: list[dict]) -> None:
    fieldnames, rows = read_existing_queue()
    if not fieldnames:
        fieldnames = [
            "id",
            "section",
            "priority",
            "title",
            "url",
            "source_type",
            "download_status",
            "read_status",
            "notes",
        ]
    rows = [row for row in rows if "OpenAlex candidate" not in row.get("notes", "")]
    existing_urls = {row.get("url", "").strip() for row in rows}
    existing_titles = {row.get("title", "").strip().lower() for row in rows}
    source_id = next_source_id(rows)
    for item in balanced_candidates(candidates):
        if len(rows) >= TARGET_QUEUE_SIZE:
            break
        if item["url"] in existing_urls or item["title"].lower() in existing_titles:
            continue
        rows.append(
            {
                "id": f"S{source_id:03d}",
                "section": item["section"],
                "priority": "medium",
                "title": item["title"],
                "url": item["url"],
                "source_type": item["source_type"],
                "download_status": item["download_status"],
                "read_status": item["read_status"],
                "notes": f"{item['year']}; {item['venue']}; {item['notes']}",
            }
        )
        source_id += 1
    write_queue(fieldnames, rows)


def year_bucket(year: int) -> str:
    if year < 2005:
        return "1997-2004"
    if year < 2013:
        return "2005-2012"
    if year < 2020:
        return "2013-2019"
    return "2020-2026"


def balanced_candidates(candidates: list[dict]) -> list[dict]:
    buckets: dict[str, list[dict]] = {
        "1997-2004": [],
        "2005-2012": [],
        "2013-2019": [],
        "2020-2026": [],
    }
    for item in candidates:
        buckets[year_bucket(int(item["year"]))].append(item)
    for bucket_rows in buckets.values():
        bucket_rows.sort(key=lambda row: (row["section"] != "technology", -int(row["year"]), row["title"]))

    ordered = []
    bucket_names = list(buckets)
    while any(buckets.values()):
        for name in bucket_names:
            if buckets[name]:
                ordered.append(buckets[name].pop(0))
    return ordered


def write_inventory(candidates: list[dict]) -> None:
    fieldnames = [
        "title",
        "year",
        "authors",
        "url",
        "source_type",
        "venue",
        "section",
        "source_index",
        "openalex_id",
        "download_status",
        "read_status",
        "notes",
    ]
    with INVENTORY_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(candidates)
    JSON_PATH.write_text(json.dumps(candidates, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    candidates = collect_openalex_candidates()
    write_inventory(candidates)
    expand_queue(candidates)
    _, queue_rows = read_existing_queue()
    print(f"openalex_candidates={len(candidates)}")
    print(f"queue_rows={len(queue_rows)}")
    print(f"inventory_tsv={INVENTORY_PATH}")
    print(f"inventory_json={JSON_PATH}")


if __name__ == "__main__":
    main()
