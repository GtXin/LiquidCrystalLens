# Rule Backcheck — Report-Facing Reference Metadata

Date: 2026-05-23

User direction: remove internal source number/title, missing ANA field lists, source type, read status, credibility notes, and license/reuse notes from report-facing reference entries.

Rule added to `./agents.md`: `./report.html` references must not display backend tracking fields. Such fields remain in backend artifacts only.

Backcheck result:

- `./analysis/scripts/link_report_citations.py` now emits only the ANA reference line and URL link for each report reference.
- `./analysis/scripts/check_ana_references.py` now fails if the generated reference section leaks backend metadata labels or classes.
- `./report.html` reference entry [196] now reads only: `Research Project-显示与成像研究室. Available at: https://idlab.buaa.edu.cn/en/Research_Field/Research_Project.htm. Accessed 2026-05-23.`
- Clean desktop/mobile visual checks are saved at `./data/metadata/visual_checks/report_clean_references_desktop_cdp_crop.png` and `./data/metadata/visual_checks/report_clean_references_mobile_cdp_crop.png`.

Validators run:

- `python3 analysis/scripts/link_report_citations.py`
- `python3 analysis/scripts/check_ana_references.py`
- `python3 analysis/scripts/check_report_assembly.py`
- `python3 analysis/scripts/check_plan_substep_status.py`
- `python3 analysis/scripts/check_plan_output_paths.py`
- HTML parse and report-facing metadata leak check
