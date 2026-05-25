# Phase 11 Session Drafting Protocol

## Title

Session-by-session workflow for drafting and reviewing `./report.html`.

## Contents

Purpose:

- Phase 11 controls the remaining report-drafting sessions.
- The user will go through the report section by section.
- Each session must leave the report, evidence trail, validation state, and next action clearer than it found them.

Session rule:

- Do not make broad report rewrites without naming the target section first.
- Before editing a section, read the relevant existing `./report.html` section, the matching processed data files, the cited references, and the current blockers in `./plan.md`.
- Draft in Simplified Chinese for report-facing content.
- Keep backend notes, ledger rows, and validation notes mostly in English.
- Keep the Xunwu-style discipline: problem first, facts and numbers next, evidence quality visible, judgment short, missing verification explicit.
- Reject polished memo style. Do not use "Xunwu-style" as a decorative label. Use `./data/metadata/phase11_xunwu_style_checklist.md` before marking a section reviewed.
- Under each major report chapter, avoid subdividing the prose into small subsections by default. Draft as a continuous investigation with paragraphs, tables, figures, and short inline lead sentences unless the user explicitly asks for subheadings or readability requires them.
- Do not show project phase mapping inside `./report.html`. Keep section-to-phase mapping in `./data/metadata/phase11_internal_section_mapping.md`.

Per-session workflow:

1. Define target.
   - Name the report chapter or, only when necessary, the specific evidence block inside it.
   - Name the related phase/substeps.
   - Name the specific user decision or research question.

2. Read evidence.
   - Read current `./report.html` text for the target section.
   - Read local processed tables that support the section.
   - Read relevant metadata notes and source-vetting rows.
   - Read referenced sources where central claims depend on them.

3. Draft narrowly.
   - Edit only the targeted section unless the user explicitly asks for cross-section changes.
   - Preserve citation anchors and figure references.
   - Do not promote blocked, unread, or preview-only sources into central evidence.
   - Replace abstract headings and openings with plain investigated objects where possible.
   - Do not add `对应计划阶段` or other project-control labels to the visible report.

4. Check claims.
   - Mark facts as verified, multi-source, single-source, vendor claim, inference, pending, or insufficient evidence where useful.
   - Require two independent vetted sources for central claims.
   - Record unresolved evidence gaps instead of smoothing them over.

5. Regenerate and validate.
   - Run `python3 analysis/scripts/link_report_citations.py` after citation changes.
   - Run `python3 analysis/scripts/check_report_assembly.py` after HTML changes.
   - Run HTML parsing after `./report.html` changes.
   - Visually inspect rendered HTML. Use browser or screenshot review at desktop and mobile widths when available.
   - If a proper renderer is unavailable, save the best available screenshot/note under `./data/metadata/visual_checks/` and record the limitation.

6. Record handoff.
   - Add or update one row in `./data/metadata/phase11_session_ledger.tsv`.
   - Update `./plan.md` Phase 11 status and affected substep status.
   - Do not skip `./plan.md` for small edits. Title, paragraph, figure, section-order, style, and cleanup edits all require a matching `./plan.md` status note when they affect `./report.html` or Phase 11 control artifacts.
   - Record blockers that must be resolved in a later session.

Session acceptance checklist:

- Target section named.
- Evidence files read.
- Report edit scoped to the target section.
- Citations linked or blocker recorded.
- Central claims have support status.
- Xunwu-style checklist applied.
- Internal section mapping updated if report section order, title, or scope changed.
- `./report.html` parses.
- Report assembly check passes or failure is recorded.
- Visual inspection completed or renderer blocker recorded.
- `./plan.md` and session ledger updated.

Current backcheck:

- Existing Phase 10 assembled `./report.html` can be used as the starting draft.
- Phase 11 has already recorded one desktop Quick Look visual check in `./data/metadata/rule_backcheck_visual_html_2026-05-23.md`.
- Full browser-controlled desktop/mobile visual QA remains open.
