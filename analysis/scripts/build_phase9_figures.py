#!/usr/bin/env python3
"""Build Phase 9 generated SVG figures from processed TSV data.

The project environment does not assume matplotlib or pandas. This script uses
only the Python standard library and writes deterministic SVG charts plus
caption/license metadata.
"""

from __future__ import annotations

import csv
import html
import re
import shutil
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
PROCESSED = DATA / "processed"
METADATA = DATA / "metadata"
FIGURES = ROOT / "figures" / "generated"
ASSET_FIGURES = ROOT / "assets" / "media" / "figures"

PALETTE = {
    "ink": "#222222",
    "muted": "#6f6f6f",
    "grid": "#d9d9d9",
    "paper": "#ffffff",
    "blue": "#2f6f9f",
    "green": "#4d8f67",
    "gold": "#b68a2e",
    "red": "#b9524a",
    "violet": "#6f5b9a",
    "cyan": "#5c8f91",
}


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(path: Path, rows: list[dict[str, str]], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def wrap_text(text: str, width: int) -> list[str]:
    """Wrap mixed Chinese/English text approximately for SVG labels."""
    if len(text) <= width:
        return [text]
    parts: list[str] = []
    current = ""
    for token in re.findall(r"[A-Za-z0-9./+-]+|[\u4e00-\u9fff]|[^\s]", text):
        add_len = len(token) if len(token) > 1 else 1
        if current and len(current) + add_len > width:
            parts.append(current)
            current = token
        else:
            current += token
    if current:
        parts.append(current)
    return parts


def svg_header(width: int, height: int, title: str, subtitle: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f"<title id=\"title\">{esc(title)}</title>",
        f"<desc id=\"desc\">{esc(subtitle)}</desc>",
        f'<rect width="{width}" height="{height}" fill="{PALETTE["paper"]}"/>',
        f'<text x="40" y="48" font-size="28" font-weight="700" fill="{PALETTE["ink"]}">{esc(title)}</text>',
        f'<text x="40" y="78" font-size="15" fill="{PALETTE["muted"]}">{esc(subtitle)}</text>',
    ]


def svg_text_block(x: int, y: int, text: str, width_chars: int, size: int = 14, fill: str | None = None, line_h: int | None = None) -> list[str]:
    fill = fill or PALETTE["ink"]
    line_h = line_h or int(size * 1.35)
    lines = []
    for idx, line in enumerate(wrap_text(text, width_chars)):
        lines.append(f'<text x="{x}" y="{y + idx * line_h}" font-size="{size}" fill="{fill}">{esc(line)}</text>')
    return lines


def count_sources(source_ids: str) -> int:
    return len([s.strip() for s in re.split(r"[;,]", source_ids or "") if s.strip()])


def build_source_funnel(rows: list[dict[str, str]], vetting_rows: list[dict[str, str]], output: Path) -> dict[str, str]:
    read = Counter(row["read_status"] for row in rows)
    download = Counter(row["download_status"] for row in rows)
    vetted = Counter(row["vetting_status"] for row in vetting_rows)
    promoted = sum(vetted.get(k, 0) for k in ["vetted_primary", "vetted_primary_limited", "vetted_comparator"])
    blocked = sum(v for k, v in read.items() if k.startswith("blocked"))
    data = [
        ("来源队列", len(rows), PALETTE["blue"]),
        ("已打开/读", read.get("opened_read", 0), PALETTE["green"]),
        ("已下载/快照", download.get("downloaded", 0), PALETTE["cyan"]),
        ("进入评审表", len(vetting_rows), PALETTE["gold"]),
        ("可谨慎采用", promoted, PALETTE["violet"]),
        ("受阻", blocked, PALETTE["red"]),
        ("未读", read.get("not_read", 0), "#9a9a9a"),
    ]
    width, height = 1100, 620
    max_v = max(v for _, v, _ in data)
    lines = svg_header(width, height, "图9-1 来源处理漏斗", f"{len(rows)}条候选来源中，已读、已下载、已评审和仍受阻的比例。")
    x0, y0, bar_h, gap = 270, 130, 38, 28
    for i, (label, value, color) in enumerate(data):
        y = y0 + i * (bar_h + gap)
        bar_w = int(650 * value / max_v)
        lines.append(f'<text x="40" y="{y + 25}" font-size="17" fill="{PALETTE["ink"]}">{esc(label)}</text>')
        lines.append(f'<rect x="{x0}" y="{y}" width="650" height="{bar_h}" fill="#eeeeee"/>')
        lines.append(f'<rect x="{x0}" y="{y}" width="{bar_w}" height="{bar_h}" fill="{color}"/>')
        lines.append(f'<text x="{x0 + bar_w + 12}" y="{y + 25}" font-size="17" font-weight="700" fill="{PALETTE["ink"]}">{value}</text>')
    lines.extend(svg_text_block(40, 565, "读过不等于可下结论；中央判断仍按central_claims_review.tsv要求两条独立证据。", 85, 14, PALETTE["muted"]))
    lines.append("</svg>")
    output.write_text("\n".join(lines), encoding="utf-8")
    return {"downloaded": str(download.get("downloaded", 0)), "opened_read": str(read.get("opened_read", 0)), "blocked": str(blocked)}


def build_metric_coverage(metric_rows: list[dict[str, str]], output: Path) -> None:
    by_metric = Counter(row["metric_name"] for row in metric_rows)
    quality = Counter(row["quality_flag"] for row in metric_rows)
    data = by_metric.most_common(12)
    width, height = 1180, 700
    lines = svg_header(width, height, "图9-2 技术指标覆盖", "第一批22条指标行显示：当前有数值，但很多仍缺样本数、误差、波长和偏振条件。")
    x0, y0, max_w = 320, 130, 520
    max_v = max(v for _, v in data) if data else 1
    colors = [PALETTE["blue"], PALETTE["green"], PALETTE["gold"], PALETTE["red"], PALETTE["violet"], PALETTE["cyan"]]
    for i, (metric, value) in enumerate(data):
        y = y0 + i * 34
        bar_w = int(max_w * value / max_v)
        lines.append(f'<text x="40" y="{y + 18}" font-size="14" fill="{PALETTE["ink"]}">{esc(metric)}</text>')
        lines.append(f'<rect x="{x0}" y="{y}" width="{max_w}" height="22" fill="#eeeeee"/>')
        lines.append(f'<rect x="{x0}" y="{y}" width="{bar_w}" height="22" fill="{colors[i % len(colors)]}"/>')
        lines.append(f'<text x="{x0 + bar_w + 8}" y="{y + 17}" font-size="14" fill="{PALETTE["ink"]}">{value}</text>')
    qx, qy = 910, 140
    lines.append(f'<text x="{qx}" y="{qy - 28}" font-size="18" font-weight="700" fill="{PALETTE["ink"]}">质量标记</text>')
    for i, (flag, value) in enumerate(quality.most_common()):
        y = qy + i * 42
        color = colors[i % len(colors)]
        lines.append(f'<circle cx="{qx + 10}" cy="{y}" r="8" fill="{color}"/>')
        lines.append(f'<text x="{qx + 28}" y="{y + 5}" font-size="14" fill="{PALETTE["ink"]}">{esc(flag)}: {value}</text>')
    lines.extend(svg_text_block(40, 640, "下一步不是增加形容词，而是把每篇论文的孔径、焦度、响应、雾度、MTF、驱动和测试条件逐行抽出来。", 100, 14, PALETTE["muted"]))
    lines.append("</svg>")
    output.write_text("\n".join(lines), encoding="utf-8")


def build_timeline(milestones: list[dict[str, str]], timeline: list[dict[str, str]], output: Path) -> None:
    events = []
    for row in milestones:
        if row.get("year", "").isdigit():
            events.append((int(row["year"]), row["milestone"], row.get("source_ids", ""), "技术"))
    for row in timeline:
        match = re.search(r"(19|20)\d{2}", row.get("date", ""))
        if match:
            label = row.get("actor", "") + " / " + row.get("event_or_output", "")
            events.append((int(match.group(0)), label, row.get("sources", ""), "组织"))
    events = sorted(events)[:24]
    width, height = 1200, 780
    lines = svg_header(width, height, "图9-4 技术与组织时间线", "同一张图放技术里程碑、公司化、资助和失败事件，避免只看论文年份。")
    if not events:
        lines.append("</svg>")
        output.write_text("\n".join(lines), encoding="utf-8")
        return
    years = [e[0] for e in events]
    min_y, max_y = min(years), max(years)
    left, right, axis_y = 90, 1110, 390
    lines.append(f'<line x1="{left}" y1="{axis_y}" x2="{right}" y2="{axis_y}" stroke="{PALETTE["ink"]}" stroke-width="2"/>')
    for year in range((min_y // 5) * 5, max_y + 1, 5):
        x = left + int((year - min_y) / max(1, max_y - min_y) * (right - left))
        lines.append(f'<line x1="{x}" y1="{axis_y - 8}" x2="{x}" y2="{axis_y + 8}" stroke="{PALETTE["grid"]}"/>')
        lines.append(f'<text x="{x - 16}" y="{axis_y + 34}" font-size="12" fill="{PALETTE["muted"]}">{year}</text>')
    lanes = {"技术": -1, "组织": 1}
    for idx, (year, label, sources, kind) in enumerate(events):
        x = left + int((year - min_y) / max(1, max_y - min_y) * (right - left))
        up = lanes.get(kind, 1)
        y = axis_y + up * (80 + (idx % 3) * 54)
        color = PALETTE["blue"] if kind == "技术" else PALETTE["gold"]
        lines.append(f'<line x1="{x}" y1="{axis_y}" x2="{x}" y2="{y}" stroke="{color}" stroke-width="1.5"/>')
        lines.append(f'<circle cx="{x}" cy="{axis_y}" r="5" fill="{color}"/>')
        box_y = y - 28 if up < 0 else y
        lines.append(f'<rect x="{max(40, min(x - 80, 1030))}" y="{box_y}" width="150" height="50" rx="4" fill="#ffffff" stroke="{color}"/>')
        lines.extend(svg_text_block(max(48, min(x - 72, 1038)), box_y + 17, f"{year} {label}", 18, 10))
    lines.append("</svg>")
    output.write_text("\n".join(lines), encoding="utf-8")


def risk_score(value: str) -> int:
    mapping = {"low": 1, "medium": 2, "medium_high": 3, "high": 4, "critical": 5}
    return mapping.get(value, 2)


def build_risk_heatmap(risks: list[dict[str, str]], output: Path) -> None:
    width, height = 980, 720
    lines = svg_header(width, height, "图9-5 风险热区", "Phase 7十五项风险按严重性和可能性定位；红区不是结论，是下一轮调查优先级。")
    left, top, cell = 180, 140, 90
    for sx in range(1, 6):
        for ly in range(1, 6):
            score = sx * ly
            color = "#f3f3f3"
            if score >= 16:
                color = "#d86a62"
            elif score >= 10:
                color = "#e8b85a"
            elif score >= 6:
                color = "#9fc38c"
            x = left + (sx - 1) * cell
            y = top + (5 - ly) * cell
            lines.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{color}" stroke="#ffffff"/>')
    lines.append(f'<text x="{left + 120}" y="{top + cell * 5 + 55}" font-size="15" fill="{PALETTE["ink"]}">严重性：低 → 高</text>')
    lines.append(f'<text x="40" y="{top + 225}" transform="rotate(-90 40 {top + 225})" font-size="15" fill="{PALETTE["ink"]}">可能性：低 → 高</text>')
    for row in risks:
        sx = risk_score(row["severity"])
        ly = risk_score(row["likelihood"])
        x = left + (sx - 1) * cell + 15
        y = top + (5 - ly) * cell + 25
        lines.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{PALETTE["ink"]}" opacity="0.85"/>')
        lines.append(f'<text x="{x - 17}" y="{y + 5}" font-size="11" font-weight="700" fill="#ffffff">{esc(row["risk_id"].replace("R7-", ""))}</text>')
    legend_y = 150
    lines.append(f'<text x="660" y="{legend_y}" font-size="17" font-weight="700" fill="{PALETTE["ink"]}">编号含义</text>')
    for i, row in enumerate(risks[:10]):
        lines.extend(svg_text_block(660, legend_y + 28 + i * 48, f'{row["risk_id"]} {row["risk_area"]}: {row["early_warning"]}', 36, 11))
    lines.append("</svg>")
    output.write_text("\n".join(lines), encoding="utf-8")


def build_china_matrix(feasibility: list[dict[str, str]], output: Path) -> None:
    width, height = 1200, 850
    lines = svg_header(width, height, "图9-6 中国路径判断矩阵", "把中国可行性拆成切入、资源、监管、FTO、客户和供应链，而不是一句“能做”。")
    x0, y0, row_h = 40, 120, 55
    cols = [("主题", 40, 250), ("证据强度", 300, 130), ("创始人含义", 440, 360), ("下一步核查", 815, 330)]
    for title, x, w in cols:
        lines.append(f'<rect x="{x}" y="{y0 - 28}" width="{w}" height="28" fill="#f2f2f2" stroke="{PALETTE["grid"]}"/>')
        lines.append(f'<text x="{x + 8}" y="{y0 - 8}" font-size="13" font-weight="700">{esc(title)}</text>')
    strength_color = {
        "strong_for_caution": PALETTE["red"],
        "high_for_problem": PALETTE["red"],
        "medium_high_risk": PALETTE["red"],
        "medium": PALETTE["gold"],
        "low": PALETTE["green"],
    }
    for i, row in enumerate(feasibility):
        y = y0 + i * row_h
        lines.append(f'<rect x="{x0}" y="{y}" width="1105" height="{row_h}" fill="{"#ffffff" if i % 2 == 0 else "#fafafa"}" stroke="{PALETTE["grid"]}"/>')
        lines.extend(svg_text_block(50, y + 20, row["track"], 21, 12))
        color = strength_color.get(row["evidence_strength"], PALETTE["blue"])
        lines.append(f'<rect x="306" y="{y + 13}" width="115" height="25" rx="4" fill="{color}"/>')
        lines.append(f'<text x="314" y="{y + 31}" font-size="11" fill="#ffffff">{esc(row["evidence_strength"])}</text>')
        lines.extend(svg_text_block(448, y + 18, row["founder_implication"], 43, 11))
        lines.extend(svg_text_block(822, y + 18, row["what_to_verify_next"], 41, 11, PALETTE["muted"]))
    lines.append("</svg>")
    output.write_text("\n".join(lines), encoding="utf-8")


def build_company_loop(resources: list[dict[str, str]], output: Path) -> None:
    width, height = 1050, 760
    lines = svg_header(width, height, "图9-7 理想公司的工程闭环", "成功公司不是单点材料公司，而是把器件、驱动、封装、测试、FTO、标准和客户验证闭合。")
    cx, cy = 525, 395
    nodes = [row["workstream"] for row in resources]
    colors = [PALETTE["blue"], PALETTE["green"], PALETTE["gold"], PALETTE["red"], PALETTE["violet"], PALETTE["cyan"], "#7a7a7a", "#9a5a3c", "#4a7c59"]
    import math
    points = []
    radius = 245
    for i, node in enumerate(nodes):
        angle = -math.pi / 2 + i * 2 * math.pi / max(1, len(nodes))
        x = cx + radius * math.cos(angle)
        y = cy + radius * math.sin(angle)
        points.append((x, y))
    for i, (x, y) in enumerate(points):
        nx, ny = points[(i + 1) % len(points)]
        lines.append(f'<line x1="{x}" y1="{y}" x2="{nx}" y2="{ny}" stroke="{PALETTE["grid"]}" stroke-width="2"/>')
    lines.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="#f7f7f7" stroke="{PALETTE["ink"]}" stroke-width="1.5"/>')
    lines.extend(svg_text_block(cx - 70, cy - 20, "客户规格 + 可复现数据", 12, 18))
    lines.extend(svg_text_block(cx - 62, cy + 24, "决定是否继续", 12, 15, PALETTE["muted"]))
    for i, ((x, y), node) in enumerate(zip(points, nodes)):
        lines.append(f'<circle cx="{x}" cy="{y}" r="48" fill="{colors[i % len(colors)]}" opacity="0.95"/>')
        wrapped = wrap_text(node, 8)[:3]
        for j, line in enumerate(wrapped):
            lines.append(f'<text x="{x - 36}" y="{y - 10 + j * 14}" font-size="11" fill="#ffffff">{esc(line)}</text>')
    lines.extend(svg_text_block(40, 700, "图中每个节点都对应phase7_resource_plan.tsv的一个工作流；任何一个节点长期缺失，报告结论都必须降级。", 95, 13, PALETTE["muted"]))
    lines.append("</svg>")
    output.write_text("\n".join(lines), encoding="utf-8")


def build_outputs() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    ASSET_FIGURES.mkdir(parents=True, exist_ok=True)
    retired_generated_ids = {"F9-02", "F9-03"}
    retired_generated_files = ["phase9_metric_coverage.svg", "phase9_route_evidence.svg"]
    for filename in retired_generated_files:
        for folder in [FIGURES, ASSET_FIGURES]:
            stale_path = folder / filename
            if stale_path.exists():
                stale_path.unlink()

    sources = read_tsv(METADATA / "source_download_queue.tsv")
    vetting = read_tsv(METADATA / "source_vetting_matrix.tsv")
    metrics = read_tsv(PROCESSED / "phase8_metric_extraction.tsv")
    milestones = read_tsv(PROCESSED / "phase5_milestones.tsv")
    timeline = read_tsv(PROCESSED / "phase6_company_institute_timeline.tsv")
    risks = read_tsv(PROCESSED / "phase7_risk_checklist.tsv")
    feasibility = read_tsv(PROCESSED / "phase7_china_feasibility_matrix.tsv")
    resources = read_tsv(PROCESSED / "phase7_resource_plan.tsv")

    figure_specs = [
        ("F9-01", "来源处理漏斗", "source_funnel", "phase9_source_funnel.svg", "data/metadata/source_download_queue.tsv; data/metadata/source_vetting_matrix.tsv"),
        ("F9-04", "技术与组织时间线", "timeline", "phase9_rd_timeline.svg", "data/processed/phase5_milestones.tsv; data/processed/phase6_company_institute_timeline.tsv"),
        ("F9-05", "风险热区", "risk_heatmap", "phase9_risk_heatmap.svg", "data/processed/phase7_risk_checklist.tsv"),
        ("F9-06", "中国路径判断矩阵", "china_matrix", "phase9_china_path_matrix.svg", "data/processed/phase7_china_feasibility_matrix.tsv"),
        ("F9-07", "理想公司的工程闭环", "company_loop", "phase9_ideal_company_loop.svg", "data/processed/phase7_resource_plan.tsv"),
    ]

    builders = {
        "source_funnel": lambda path: build_source_funnel(sources, vetting, path),
        "metric_coverage": lambda path: build_metric_coverage(metrics, path),
        "timeline": lambda path: build_timeline(milestones, timeline, path),
        "risk_heatmap": lambda path: build_risk_heatmap(risks, path),
        "china_matrix": lambda path: build_china_matrix(feasibility, path),
        "company_loop": lambda path: build_company_loop(resources, path),
    }

    manifest_rows = []
    for fig_id, title, kind, filename, data_sources in figure_specs:
        out = FIGURES / filename
        builders[kind](out)
        asset = ASSET_FIGURES / filename
        shutil.copyfile(out, asset)
        manifest_rows.append(
            {
                "figure_id": fig_id,
                "title": title,
                "contents": f"Generated SVG chart for {title}.",
                "file_path": f"./figures/generated/{filename}",
                "asset_path": f"./assets/media/figures/{filename}",
                "data_sources": data_sources,
                "caption": f"{title}。数据来自本仓库处理表；图表由analysis/scripts/build_phase9_figures.py生成。",
                "alt_text": f"{title}，展示液晶透镜报告的证据、指标、风险或中国路径结构。",
                "license_note": "Generated from local processed data; no external image reused.",
                "method_note": "Standard-library Python script writes SVG and metadata deterministically.",
            }
        )

    write_tsv(
        PROCESSED / "phase9_figure_manifest.tsv",
        manifest_rows,
        ["figure_id", "title", "contents", "file_path", "asset_path", "data_sources", "caption", "alt_text", "license_note", "method_note"],
    )

    read = Counter(row["read_status"] for row in sources)
    download = Counter(row["download_status"] for row in sources)
    blocked = sum(v for k, v in read.items() if k.startswith("blocked"))
    vetting_status = Counter(row["vetting_status"] for row in vetting)
    source_summary = [
        {"metric": "total_queue_rows", "value": str(len(sources)), "contents": "Rows in source_download_queue.tsv."},
        {"metric": "opened_read", "value": str(read.get("opened_read", 0)), "contents": "Sources marked opened_read."},
        {"metric": "previewed", "value": str(read.get("previewed", 0)), "contents": "Sources only previewed."},
        {"metric": "blocked", "value": str(blocked), "contents": "Sources with blocked_* read status."},
        {"metric": "not_read", "value": str(read.get("not_read", 0)), "contents": "Sources not yet opened/read."},
        {"metric": "downloaded", "value": str(download.get("downloaded", 0)), "contents": "Sources with local download or snapshot status."},
        {"metric": "vetting_rows", "value": str(len(vetting)), "contents": "Rows in source_vetting_matrix.tsv."},
        {"metric": "promoted_primary_limited_comparator", "value": str(sum(vetting_status.get(k, 0) for k in ["vetted_primary", "vetted_primary_limited", "vetted_comparator"])), "contents": "Sources promoted for cautious report use."},
        {"metric": "metric_rows", "value": str(len(metrics)), "contents": "Rows in phase8_metric_extraction.tsv."},
        {"metric": "generated_figures", "value": str(len(manifest_rows)), "contents": "SVG figures generated for report assembly."},
    ]
    write_tsv(PROCESSED / "phase9_source_readiness_summary.tsv", source_summary, ["metric", "value", "contents"])

    generated_ids = {row["figure_id"] for row in manifest_rows}
    captions_path = ROOT / "figures" / "captions.csv"
    preserved_captions: list[dict[str, str]] = []
    if captions_path.exists():
        with captions_path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if row.get("figure_id") not in generated_ids and row.get("figure_id") not in retired_generated_ids:
                    preserved_captions.append(row)

    with captions_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["figure_id", "title", "contents", "alt_text", "source", "data_reference", "license_note"])
        writer.writeheader()
        for row in manifest_rows:
            writer.writerow(
                {
                    "figure_id": row["figure_id"],
                    "title": row["title"],
                    "contents": row["caption"],
                    "alt_text": row["alt_text"],
                    "source": "local generated analysis",
                    "data_reference": row["data_sources"],
                    "license_note": row["license_note"],
                }
            )
        writer.writerows(preserved_captions)

    licenses_path = ROOT / "figures" / "licenses.csv"
    preserved_licenses: list[dict[str, str]] = []
    if licenses_path.exists():
        with licenses_path.open(newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                if row.get("asset_id") not in generated_ids and row.get("asset_id") not in retired_generated_ids:
                    preserved_licenses.append(row)

    with licenses_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["asset_id", "title", "contents", "source_url", "author", "license", "access_date", "allowed_use", "notes"])
        writer.writeheader()
        for row in manifest_rows:
            writer.writerow(
                {
                    "asset_id": row["figure_id"],
                    "title": row["title"],
                    "contents": row["asset_path"],
                    "source_url": row["data_sources"],
                    "author": "Generated by analysis/scripts/build_phase9_figures.py",
                    "license": "Project-generated from local processed data",
                    "access_date": "2026-05-23",
                    "allowed_use": "Report internal/public use allowed; no external media reused.",
                    "notes": row["method_note"],
                }
            )
        writer.writerows(preserved_licenses)


if __name__ == "__main__":
    build_outputs()
    print("Generated Phase 9 figures and metadata.")
