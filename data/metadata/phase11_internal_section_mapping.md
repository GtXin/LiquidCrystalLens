# Phase 11 Internal Report Section Mapping

## Title

Internal mapping between `./report.html` sections and project phases.

## Contents

Purpose:

- Keep section-to-phase traceability outside the public report.
- Do not show `对应阶段`, `对应计划阶段`, or project phase labels inside `./report.html`.
- Use this file when deciding which evidence files, processed tables, and validation checks belong to each report section.

Current mapping:

| Report section id | Report section title | Internal phases and substeps | Main evidence locations |
|---|---|---|---|
| `technology-options` | 一、液晶透镜的技术沿革 | Phase 5; Phase 8; Phase 9; Phase 11 | `./data/processed/phase5_technology_routes.tsv`; `./data/processed/phase5_technology_dimensions.tsv`; `./data/processed/phase5_technology_dimension_matrix.tsv`; `./data/processed/phase5_technology_path_matrix.tsv`; `./data/processed/phase5_application_comparator_matrix.tsv`; `./data/processed/phase5_measurement_methods.tsv`; `./data/processed/phase8_metric_extraction.tsv`; `./figures/generated/`; `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`; `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`; `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`; `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`; sources [2], [15], [34], [201] |
| `manufacturing-process` | 二、液晶镜片的制造流程综述 | Phase 5; Phase 6; Phase 8; Phase 10; Phase 11 | `./data/processed/phase5_manufacturing_process.tsv`; `./data/processed/phase5_manufacturing_closure_checklist.tsv`; `./data/processed/phase7_risk_checklist.tsv`; `./data/processed/phase8_metric_extraction.tsv`; sources [2], [3], [5], [10], [11], [12], [161], [163], [164], [169], [171], [175], [177], [186], [187], [199], [200] |
| `institutes-grants` | 三、液晶镜片的研究 | Phase 3; Phase 4; Phase 6 | `./data/processed/phase6_institute_roster.tsv`; `./data/metadata/source_vetting_matrix.tsv`; `./references.md` |
| `company-survey` | 四、液晶镜片的产品化 | Phase 4; Phase 5; Phase 6 | `./data/processed/phase6_company_survey.tsv`; `./data/processed/phase6_pixeloptics_case_study.tsv`; `./data/metadata/source_vetting_matrix.tsv` |
| `rd-organization-history` | 五、技术从学校到公司怎样走 | Phase 6; Phase 7 | `./data/processed/phase6_rd_models.tsv`; `./data/processed/phase6_company_institute_timeline.tsv`; `./data/metadata/phase6_companies_institutes_rd_models.md` |
| `productization-market` | 六、样品到产品卡在哪里 | Phase 5; Phase 6; Phase 8; Phase 9 | `./data/processed/phase8_quantitative_claims.tsv`; `./data/processed/phase8_evidence_gap_priority.tsv`; `./data/processed/phase9_figure_manifest.tsv` |
| `china-path` | 七、在中国做，先查哪几件事 | Phase 7; Phase 8 | `./data/processed/phase7_china_feasibility_matrix.tsv`; `./data/processed/phase7_resource_plan.tsv`; `./data/processed/phase7_risk_checklist.tsv`; `./data/raw/source_texts/phase7_china/` |
| `evidence-gaps` | 八、还有哪些没有查清 | Phase 8; Phase 9; Phase 11 | `./data/metadata/phase8_extraction_backlog.tsv`; `./data/metadata/phase8_customer_interview_protocol.md`; `./data/processed/phase8_evidence_gap_priority.tsv` |
| `analysis-figures` | 九、已经整理出来的数和图 | Phase 9; Phase 10 | `./analysis/scripts/build_phase9_figures.py`; `./data/processed/phase9_figure_manifest.tsv`; `./figures/captions.csv`; `./figures/licenses.csv` |
| `ideal-company` | 最后判断：什么样的公司能做成 | Phase 10; Phase 11 | `./report.html`; `./data/metadata/phase10_assembly_notes.md`; `./data/metadata/phase11_xunwu_style_checklist.md` |
| `summary` | 先说已经查到什么 | Phase 2; Phase 10; Phase 11 | `./data/metadata/phase2_architecture_wrapup.md`; `./data/processed/phase10_citation_index.tsv`; `./data/metadata/phase11_session_ledger.tsv` |
| `appendix` | 附录：数据、图表和来源 | All phases | `./data/schema.md`; `./README-reproducibility.md`; `./figures/licenses.csv`; `./data/raw/collection_manifest.tsv` |
| `references` | 参考文献 | Phase 3; Phase 4; Phase 10; Phase 11 | `./references.md`; `./data/metadata/source_download_queue.tsv`; `./analysis/scripts/link_report_citations.py`; `./analysis/scripts/check_ana_references.py`; `./data/processed/phase10_citation_index.tsv`; `./data/metadata/phase10_ana_material_reading_queue.tsv`; `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md`; `./data/metadata/rule_backcheck_remove_visible_ana_keyword_2026-05-23.md`; `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md`; `./data/metadata/visual_checks/report_ana_references_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_ana_references_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_clean_references_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_clean_references_desktop_cdp_crop.png` |

Rule:

- Any future report section move or title change must update this file in the same turn.
- Any future `./report.html` edit must not reintroduce visible project-phase labels.
