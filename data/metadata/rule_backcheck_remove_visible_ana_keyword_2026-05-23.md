# Rule Backcheck — Remove Visible ANA Keyword

Date: 2026-05-23

User direction: remove the visible `ANA:` keyword from each reference entry.

Rule added:

- Backend citation tracking may still use ANA fields and validators.
- `./report.html` reference entries must not print the literal `ANA:` prefix before each item.
- Report-facing references should show the citation text directly, followed by the URL link.

Backcheck result:

- `./analysis/scripts/link_report_citations.py` now emits `<p class="ana-reference">Citation text...</p>` without `<span class="ref-label">ANA:</span>`.
- `./analysis/scripts/check_ana_references.py` now fails if `ANA:` or `ref-label` appears in the report reference section.
- `./report.html` reference entries have been regenerated without the visible `ANA:` keyword.
- `./report.html` no longer contains the unused `.ref-label` CSS.

Validators run:

- `python3 analysis/scripts/link_report_citations.py`
- `python3 analysis/scripts/check_ana_references.py`
- `python3 analysis/scripts/check_report_assembly.py`
- Report reference forbidden-token scan
- Desktop and mobile visual checks
