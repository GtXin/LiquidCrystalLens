# Rule Backcheck - ANA Citation Format

## Title

ANA citation-format rule added on 2026-05-23.

## Contents

New rule:

- Final report-facing citations and bibliography must use ANA format.
- Do not silently substitute APA, AMA, IEEE, Chicago, GB/T, or another citation style for ANA.
- Internal numbered citation anchors may remain during drafting for traceability, but the publication-ready `./report.html` reference section must be converted to ANA format before release.
- Missing metadata needed for ANA format must be marked explicitly; agents must not invent author names, dates, journal names, issue numbers, DOI values, or access dates.

Backcheck scope:

- `./agents.md`
- `./report.html`
- `./references.md`
- `./analysis/scripts/link_report_citations.py`
- `./data/processed/phase10_citation_index.tsv`
- `./plan.md`
- `./data/metadata/phase11_session_ledger.tsv`

Backcheck result:

- Current `./report.html` still uses internal numbered citation anchors and a generated numbered reference appendix.
- Current `./references.md` stores source metadata, URLs, read status, credibility notes, and license notes, but it is not an ANA-formatted bibliography.
- `./analysis/scripts/link_report_citations.py` currently generates a numbered in-page reference section, not an ANA-formatted reference section.
- This is acceptable for drafting and traceability, but it is now a release blocker before publication.

Required future action:

- Add or update a citation formatting pass that renders the report-facing bibliography in ANA format.
- Preserve source traceability and access-date fields while converting the visible bibliography.
- Record missing ANA fields per source rather than fabricating them.
