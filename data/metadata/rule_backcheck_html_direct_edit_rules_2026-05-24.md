# HTML Direct Edit Rules Backcheck

Date: 2026-05-24

## Rule Added

The HTML Reverse Sync workflow now has explicit direct-edit rules. User edits to `./report.html` must be preserved as report-facing input unless they break HTML validity, citations, evidence boundaries, assets, or visual readability.

## Required Handling

- Do not overwrite user-edited HTML with an older generated draft.
- Use `./data/metadata/html_edit_snapshots/` as a baseline folder, not as an automatic restore source.
- Classify direct HTML edits before backend sync.
- Push structural edits into `./plan.md`.
- Push citation edits into `./references.md`, citation index files, and citation validators.
- Push new source/data claims into `./research_log.md`, source queues, raw manifests, and processed TSVs before treating them as central evidence.
- Run visual QA for every changed `./report.html`.
- If an edit cannot be classified confidently, keep the HTML change, mark sync as partial, and record the blocker in the Phase 11 ledger.

## Backcheck Result

This turn changed only workflow/control files and did not modify `./report.html`. Therefore no direct HTML edit required reverse-sync, citation regeneration, or new visual screenshots.

The rule is recorded in `./agents.md`, `./data/metadata/html_edit_snapshots/README.md`, `./plan.md`, `./data/metadata/phase_status_audit_2026-05-23.md`, and `./data/metadata/phase11_session_ledger.tsv`.
