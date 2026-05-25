# HTML Reverse Sync Rule Backcheck

Date: 2026-05-24

## Rule Added

User-edited `./report.html` is allowed in the workflow. After the user finishes a direct HTML/WYSIWYG edit, the agent must treat the edited HTML as report-facing input and reverse-sync the affected backend records instead of overwriting the user's edits.

## Reverse-Sync Categories

- Prose-only edits: update `./plan.md`, `./data/metadata/phase11_session_ledger.tsv`, and the dated phase audit.
- Layout/style edits: update report QA notes and run desktop/mobile visual inspection.
- Heading or section-structure edits: update `./plan.md`, `./data/metadata/phase11_internal_section_mapping.md`, and any affected release checklist.
- Citation or reference edits: update `./references.md`, regenerate the report citation index, and run citation validators.
- New source, company, patent, figure, or data claims: update `./research_log.md`, `./data/metadata/source_download_queue.tsv`, `./data/raw/collection_manifest.tsv`, and relevant `./data/processed/*.tsv`.
- Figure or asset edits: update `./assets/`, `./figures/`, captions, and backend media/license registers.

## Backcheck Result

No external user-edited HTML diff was present in this turn. Current `./report.html` remains the agent-edited file from P11-S66, with linked citations and the Table 9 width correction already recorded in `./plan.md`, the Phase 11 ledger, and the phase audit.

The new workflow rule is now recorded in `./agents.md`, `./plan.md`, this backcheck file, `./data/metadata/html_edit_snapshots/README.md`, `./data/metadata/phase11_session_ledger.tsv`, and `./data/metadata/phase_status_audit_2026-05-23.md`.

## Required Next Action

When the user directly edits `./report.html`, compare the changed HTML against the best available baseline, classify each change category, update the matching backend artifacts, run validators, perform visual QA, and record the reverse-sync as a new Phase 11 ledger row.

Unsupported new central facts introduced in edited HTML must not become central conclusions until source material is opened, read, recorded, and cited.
