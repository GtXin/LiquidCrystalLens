# Rule Backcheck: Report-Facing License Prose

## Title

Remove license-clearance prose from report-facing text.

## Contents

User correction on 2026-05-23:

- Delete phrases such as `原文为 MDPI 开放获取文章，按 Creative Commons Attribution 条款署名引用。`
- Add a rule to prevent similar report-facing prose.

Rule added to `./agents.md`:

- `./report.html` captions, body prose, and generated reference entries should identify and cite sources, but should not carry copyright, reuse-permission, Creative Commons, open-access, `CC BY`, or license-clearance explanations.
- License and reuse details stay in backend artifacts such as `./references.md`, `./figures/licenses.csv`, `./data/metadata/phase8_media_license_register.tsv`, and release-review notes.

Backcheck performed:

- Removed Creative Commons / open-access phrases from Figure 1 and Figure 2 captions in `./report.html`.
- Updated `./analysis/scripts/link_report_citations.py` so regenerated report references do not emit `许可：...` lines.
- Regenerated `./report.html` references with `python3 analysis/scripts/link_report_citations.py`.
- Reworded the report-facing media row and appendix label so clearance mechanics remain a backend concern.

Search check:

- `rg -n "Creative Commons|CC BY|开放获取|署名引用|Attribution|license-clearance|license_clearance|许可：|原文为|原文按" report.html`
- Result: no matches.

Remaining note:

- Backend license metadata remains in `./references.md`, `./figures/licenses.csv`, `./data/metadata/phase8_media_license_register.tsv`, and related files. That is intentional and required for release review.
