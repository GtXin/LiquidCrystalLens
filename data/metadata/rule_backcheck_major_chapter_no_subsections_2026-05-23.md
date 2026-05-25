# Rule Backcheck — Major Chapters Without Default Subsections

Date: 2026-05-23

User direction: 大章节下原则不分小章节.

Rule added:

- Major report chapters should normally be written as continuous investigative prose.
- Do not split a chapter into small subsections by default.
- Use paragraphs, tables, figures, and short inline lead sentences to carry subproblems.
- Add visible subheadings only when the user explicitly asks, when a table/figure block needs a label, or when readability would otherwise break.

Backcheck result:

- `./agents.md` now contains this as a report-writing rule.
- `./data/metadata/phase11_xunwu_style_checklist.md` now treats fewer nested headings as a style target.
- `./data/metadata/phase11_session_drafting_protocol.md` now asks future sessions to target chapters or evidence blocks rather than routine subsections.
- `./plan.md` has been updated so the Xunwu-structure lesson no longer says to use short subsections.
- Existing `./report.html` still has subheadings from earlier drafting; future user-led drafting sessions should flatten them when rewriting each chapter, instead of doing an unrelated global restructure now.

Validators run:

- `python3 analysis/scripts/check_plan_substep_status.py`
- `python3 analysis/scripts/check_plan_output_paths.py`
- TSV parse for `./data/metadata/phase11_session_ledger.tsv`
- Rule text backcheck
- `git diff --check`
