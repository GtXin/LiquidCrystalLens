# Xunwu-Style Correction Backcheck

## Title

Backcheck after user identified the current report as too far from Xunwu-style.

## Contents

User finding:

- The report is still too far from `寻乌调查`.
- It reads too much like a polished memo or "lanyuange" style.

Rule added:

- Phase 11 must reject decorative Xunwu labeling, abstract-first openings, consultancy-style headings, and broad nouns that are not tied to checked facts.
- Each edited section must start from concrete investigated objects, facts, numbers, evidence quality, contradiction, and short judgment.

Backcheck performed:

- Reviewed the current `./report.html` opening and section labels.
- Found explicit decorative label `寻乌调查式液晶透镜研究`.
- Found abstract/memo-style headings such as `摘要`, `技术选项和路线分叉`, `产品化关口`, `证据缺口`, and `图表和可复现分析`.
- Added `./data/metadata/phase11_xunwu_style_checklist.md`.
- Updated `./agents.md` with the anti-lanyuan-style rule.
- Updated `./report.html` title, opening framing, table of contents labels, and first-level headings as a first correction.

Remaining style debt:

- Body paragraphs still need section-by-section rewrite.
- Each future Phase 11 drafting session should choose one section, read its evidence files, and rewrite the prose so it follows the checklist.
- The final report should feel like an investigation of concrete materials, not a literature-review deck.
