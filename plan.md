# Report Plan

## Title

液晶镜片调查

## Objective

Produce an evidence-led investigation report about liquid crystal lenses. The final report must be in Simplified Chinese, HTML-first, concise, and modeled on Xunwu-style field investigation: facts, numbers, actors, relationships, evidence quality, then judgment.

## Scope

- Technical background and prior research
- Companies, institutes, patents, and commercial claims
- Measurement methods, datasets, and reproducible analysis
- Approved interviews and field notes where available
- Charts, tables, photos, diagrams, captions, and license metadata
- Final `./report.html` and supporting assets

## Deliverables

- `./report.html` with Chinese narrative, figures, citations, and appendices
- `./references.md` with numbered sources, access dates, source types, and credibility notes
- `./research_log.md` with queries, search channels, and top hits
- `./data/schema.md` with fields, units, and naming conventions
- `./data/raw/` and `./data/processed/` for raw and processed data
- `./analysis/scripts/` or `./analysis/notebooks/` for reproducible figures
- `./figures/` for images, charts, captions, and license metadata
- `./README.md` and `./README-reproducibility.md`

## Language Policy

- The report itself is Chinese.
- Report-facing section titles, captions, figure labels, recommendations, and summaries are Chinese.
- Backend docs, project-control files, schemas, and logs are mostly English.
- English source titles and technical terms may remain in English.

## Writing Method

- Facts before judgment.
- Materials before synthesis.
- One point per paragraph.
- Tables before long descriptive paragraphs.
- No promotional language.
- Separate verified facts, single-source claims, vendor claims, inference, and unknowns.
- Every major report section must include at least one source, table, figure, limitation, or verification item.
- Do not use "寻乌调查式" as decoration in the report title or body. The report should prove the method through concrete investigated objects, not through the label.
- Avoid polished memo or "lanyuange" style: no abstract-first openings, no broad strategic nouns unless tied immediately to names, dates, numbers, documents, products, patents, customers, or missing evidence.

## Xunwu-Style Report Structure

### Section Order

Each main Chinese report section should usually follow this order:

1. 本节问题
2. 已见事实
3. 数字、表格或材料清单
4. 来源和可信度
5. 主要结论
6. 待核实事实

### Conciseness Constraints

- Avoid abstract openings.
- Avoid value judgments without sources.
- Prefer nouns, numbers, dates, and relationships over adjectives.
- Keep technical explanations short and local to the judgment they support.
- Do not rank companies or institutes by impression.
- Write "不足以判断" when the evidence is not enough.

## Phases

## Phase Status

| Phase | Status | Outputs | Remaining blockers |
|---|---|---|---|
| Phase 1 — Repository Structure | Complete; retroactively audited | `./.gitignore`, `./README.md`, `./README-reproducibility.md`, `./data/`, `./analysis/`, `./figures/`, `./assets/`, `./templates/`, `./data/metadata/phase_status_audit_2026-05-23.md` | None for skeleton setup |
| Phase 2 — Report Architecture | Complete for first research pass; retroactively audited | `./report.html`, `./data/metadata/phase2_architecture_wrapup.md`, `./data/metadata/xunwudiaocha_12371_2026-05-23.json`, `./data/raw/source_texts/xunwudiaocha_12371_2026-05-23.pdf`, `./data/metadata/phase_status_audit_2026-05-23.md` | May revise after source evidence changes the structure |
| Phase 3 — Source Discovery | In progress; 1997-present inventory and 218 numbered references built; 50-source opened/read target met; local source snapshots increased after Apple/Meta, BOE/Samsung, Huawei, Rokid/XREAL, and Japan addenda | `./research_log.md`, `./references.md`, `./data/metadata/phase3_candidate_sources.json`, `./data/metadata/source_inventory_targets.md`, `./data/metadata/source_inventory_1997_present.tsv`, `./data/metadata/source_download_queue.tsv`, `./data/raw/source_texts/phase7_china/`, `./data/raw/source_texts/phase8_metrics/`, `./data/raw/source_texts/phase11/`, `./data/raw/collection_manifest.tsv` | Queue read status is 5 previewed, 84 opened/read, 6 blocked, 123 not read. Download status is 38 downloaded source-queue rows, 180 not downloaded, and 40 collection-manifest rows. Entries [16]-[218] are queue-derived candidates, not all vetted. Need CNIPA/NSFC/CNKI, J-PlatPat, customer, supplier, and metric extraction |
| Phase 4 — Source Vetting | Started; 78-source matrix, detailed vetting protocol, and next reading queue created; promoted-source target met | `./data/metadata/source_vetting_matrix.tsv`, `./data/metadata/central_claims_review.tsv`, `./data/metadata/phase4_vetting_summary.md`, `./data/metadata/phase4_vetting_protocol.md`, `./data/metadata/phase4_next_reading_queue.tsv`, updated `./references.md` notes | Need full vetting of remaining queue; company, market, patent legal-status, PixelOptics root-cause, and China feasibility claims still need corroboration |
| Phase 5 — Technology Landscape | Started; first-pass route taxonomy, highlighted three-dimension conclusion, highlighted first-chapter platform-selection main conclusion, first-chapter application-level comparator judgment, GRIN/Fresnel electric-control eyeglass-priority judgment, three-dimension column matrix with core-question rows, Fresnel/diffractive spatial merge, six-route checklist matrix, manufacturing-closure checklist moved into Section 2, manufacturing-process chapter scaffold, numbered first-section technology tables, web-sourced Figure 2, glossary, metric table, milestone table, and Chinese report section drafted; first-section metric-coverage chart, measurement-rubric interlude, and visible summary-judgment headings removed from `./report.html`; first-section `待核实事实` now follows the first-chapter conclusion | `./data/processed/phase5_glossary.tsv`, `./data/processed/phase5_technology_routes.tsv`, `./data/processed/phase5_technology_dimensions.tsv`, `./data/processed/phase5_technology_dimension_matrix.tsv`, `./data/processed/phase5_technology_path_matrix.tsv`, `./data/processed/phase5_application_comparator_matrix.tsv`, `./data/processed/phase5_manufacturing_closure_checklist.tsv`, `./data/processed/phase5_manufacturing_process.tsv`, `./data/processed/phase5_measurement_methods.tsv`, `./data/processed/phase5_milestones.tsv`, `./data/metadata/phase5_technology_landscape.md`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, updated `./report.html`, updated `./references.md`, updated `./research_log.md` | Need full-text extraction for S003, S019, S040, S164; numeric metric normalization; official comparator sources for Varioptic/Corning, Alvarez, MEMS, and mechanical zoom; comparator routes and patents still thin |
| Phase 6 — Companies, Institutes, and R&D Models | Complete for first pass with detailed PixelOptics case study; company survey and timeline now include Apple, Meta/Oculus, BOE, Samsung/Samsung Display, Huawei, Olympus, Casio, and Osaka University/JST START patent/FTO/application-definition/project lines plus a searched-but-no-productization-evidence negative list | `./data/processed/phase6_company_survey.tsv`, `./data/processed/phase6_institute_roster.tsv`, `./data/processed/phase6_rd_models.tsv`, `./data/processed/phase6_company_institute_timeline.tsv`, `./data/processed/phase6_pixeloptics_case_study.tsv`, `./data/processed/phase6_searched_no_evidence.tsv`, `./data/metadata/phase6_companies_institutes_rd_models.md`, updated `./report.html`, updated `./references.md`, updated `./research_log.md` | Needs customer/shipment evidence, official patent-office legal-status checks, Laval license corroboration, current company status for Deep Optics/LirOptic/IXI, Apple/Meta/BOE/Samsung/Huawei/Japan claim-chart/FTO review, PixelOptics court/IP-transfer records, and China/Japan-specific institute/company expansion |
| Phase 7 — China Company Feasibility | Complete for first pass; China feasibility matrix, resource plan, risk checklist, source snapshots, and Chinese report section drafted | `./data/processed/phase7_china_feasibility_matrix.tsv`, `./data/processed/phase7_resource_plan.tsv`, `./data/processed/phase7_risk_checklist.tsv`, `./data/metadata/phase7_china_company_feasibility.md`, `./data/raw/source_texts/phase7_china/`, updated `./report.html`, updated `./references.md`, updated `./research_log.md` | Needs CNIPA/FTO, official NSFC/CNKI, full standards texts, regulatory classification opinion, supplier quotes, and customer pilots |
| Phase 8 — Data Design and Collection | Complete for first pass; metric extraction, quantitative claims, standards/regulatory matrix, gap priority list, backlog, customer protocol, media register, two cleared report figure assets, and expanded raw manifest created | `./data/schema.md`, `./data/metadata/phase8_collection_plan.tsv`, `./data/metadata/phase8_measurement_protocol.md`, `./data/metadata/phase8_media_license_register.tsv`, `./data/metadata/phase8_extraction_backlog.tsv`, `./data/metadata/phase8_customer_interview_protocol.md`, `./data/processed/phase8_metric_extraction.tsv`, `./data/processed/phase8_quantitative_claims.tsv`, `./data/processed/phase8_standards_regulatory_matrix.tsv`, `./data/processed/phase8_evidence_gap_priority.tsv`, `./data/raw/source_texts/phase8_metrics/`, `./data/raw/source_texts/phase11/`, `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, `./data/raw/collection_manifest.tsv` | Need 80+ full-text metric rows, standards full texts, CNIPA/FTO, customer fieldwork with consent, and clearance for any external media beyond the two cleared report figures |
| Phase 9 — Analysis and Figure Production | Complete for first pass; reproducible SVG figure script now generates five report-facing charts after retiring the route-strength and metric-coverage charts; captions, license records, source-readiness summary, and figure manifest updated | `./analysis/scripts/build_phase9_figures.py`, `./figures/generated/`, `./assets/media/figures/`, `./figures/captions.csv`, `./figures/licenses.csv`, `./data/processed/phase9_figure_manifest.tsv`, `./data/processed/phase9_source_readiness_summary.tsv`, `./data/metadata/phase9_analysis_notes.md`, updated `./README-reproducibility.md` | Need deeper metrics before route ranking, browser visual QA, and additional figures after customer, cost, FTO, and standards data exist |
| Phase 10 — HTML Assembly | Complete for first pass; HTML now has TOC, Phase 8 data summary, five Phase 9 report-facing figures, internal citation links, clean ANA-formatted reference appendix without visible ANA keyword or backend metadata fields, ANA material-reading queue, [196] material-read publisher/container improvement, asset manifest, and assembly link check; manufacturing-process chapter added as new Section 2 and now contains manufacturing closure and a strengthened manufacturing-first main conclusion; Section 3 is retitled/reframed as `液晶镜片的研究` with Kent State/UCF first, BUAA centered, side lines afterward, less mechanical opening prose, and a sharper institution-experience conclusion; Section 4 is retitled `液晶镜片的产品化`, sorted by key public-evidence year, now states that chronology is not ranking and separates direct LC-lens companies, manufacturing/display actors, product/platform/system companies, adjacent comparators, and Japan patent/project lines; it includes Apple/Meta/BOE/Samsung/Huawei/Olympus/Casio/Osaka-JST evidence as FTO/problem-definition/display-factory/application-entry/project evidence, and includes a searched-but-no-productization-evidence table; later report chapters from Section 3 through appendix have been flattened into no-subsection continuous style with focus conclusions and responsive tables; first-section three-dimension breakdown now uses scalable toggle tables; first-section Figure 9-2 and measurement-rubric block removed; Section 2.5 evidence-tier subsection removed; first-section `待核实事实` now follows the first-chapter conclusion | `./report.html`, `./templates/report_template.html`, `./analysis/scripts/link_report_citations.py`, `./analysis/scripts/check_ana_references.py`, `./analysis/scripts/check_report_assembly.py`, `./data/processed/phase10_citation_index.tsv`, `./data/metadata/phase10_ana_material_reading_queue.tsv`, `./data/processed/phase10_asset_manifest.tsv`, `./data/processed/phase10_link_check.tsv`, `./data/metadata/phase10_assembly_notes.md`, `./assets/media/figures/` | Needs external link fetching/checking, accessibility review beyond alt text, exact ANA style-spec clarification, material-level ANA metadata completion for the other cited sources, full-report visual QA, and backend license review before publication |
| Phase 11 — Review and Release | Started; now controls session-by-session report drafting, Xunwu-style correction, internal section mapping, mandatory plan updates, user-direction track record, visual HTML inspection, sourced first-section principle figure, web-sourced Figure 2, first-section table numbering, Fresnel/diffractive spatial merge, ANA citation-format rule, stricter ANA material-reading/completeness rule, major-chapter no-default-subsections rule, ANA-formatted report references without visible ANA keyword, report-facing source-metadata suppression rule, report-facing license-prose removal rule, highlighted three-dimension judgment, highlighted first-chapter platform-selection main conclusion, first-chapter application-level comparator conclusion, GRIN/Fresnel electric-control eyeglass-priority conclusion, first-section three-dimension column framework with core-question rows, redone six-route checklist, added Section 2 manufacturing-process overview, moved manufacturing closure into Section 2, strengthened Chapter 2 main conclusion around manufacturing as prerequisite, flattened Sections 3-9/final judgment/summary/appendix into no-subsection investigative style, polished Chapter 3 opening away from machine-like placement language, sharpened Chapter 3 conclusion around historical/institutional/industrial experience, retitled Section 4 as `液晶镜片的产品化`, sorted Chapter 4 company survey by key public-evidence year, clarified that the chronology is not ranking and splits company types into direct LC-lens actors, manufacturing/display actors, product/platform/system actors, adjacent comparators, and Japan patent/project lines, added Apple/Meta/BOE/Samsung/Huawei/Olympus/Casio/Osaka-JST patent/FTO/project lines, added a searched-but-no-productization-evidence list, made later large tables responsive, removed residual Section 1 manufacturing-closure wording, rewrote Chapter 2 opening/lead-ins to follow Chapter 1 style, retired route-strength and metric-coverage charts, removed measurement-rubric block, removed visible summary-judgment headings, removed Section 2.5 evidence-tier subsection, placed first-section `待核实事实` directly after the first-chapter conclusion, added HTML Reverse Sync workflow and direct-edit preservation rules for user-edited `report.html`, and release review | `./data/metadata/phase11_session_drafting_protocol.md`, `./data/metadata/phase11_session_ledger.tsv`, `./data/metadata/rule_backcheck_html_reverse_sync_2026-05-24.md`, `./data/metadata/rule_backcheck_html_direct_edit_rules_2026-05-24.md`, `./data/metadata/html_edit_snapshots/README.md`, `./data/metadata/phase11_xunwu_style_checklist.md`, `./data/metadata/phase11_internal_section_mapping.md`, `./data/metadata/rule_backcheck_phase11_plan_update_2026-05-23.md`, `./data/metadata/rule_backcheck_xunwu_style_2026-05-23.md`, `./data/metadata/rule_backcheck_phase11_session_drafting_2026-05-23.md`, `./data/metadata/rule_backcheck_visual_html_2026-05-23.md`, `./data/metadata/rule_backcheck_ana_citation_format_2026-05-23.md`, `./data/metadata/rule_backcheck_remove_visible_ana_keyword_2026-05-23.md`, `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md`, `./data/metadata/rule_backcheck_major_chapter_no_subsections_2026-05-23.md`, `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`, `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md`, `./analysis/scripts/check_ana_references.py`, `./data/metadata/phase10_ana_material_reading_queue.tsv`, `./data/metadata/visual_checks/report_section4_actor_type_intro_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_actor_type_intro_mobile_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_no_evidence_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_no_evidence_mobile_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_japan_company_lines_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_japan_company_lines_mobile_cdp_crop.png`, `./data/raw/source_texts/phase11/S202_apple_us11221488b1_tunable_foveated_lens.html`, `./data/raw/source_texts/phase11/S203_apple_us12306472b1_passive_matrix_lens.html`, `./data/raw/source_texts/phase11/S204_meta_us10248001b1_hmd_lc_lens.html`, `./data/raw/source_texts/phase11/S205_meta_us11880113b2_hybrid_lc_lenses.html`, `./data/raw/source_texts/phase11/S206_boe_us12092919b2_lc_lens_display.html`, `./data/raw/source_texts/phase11/S207_samsung_us8279362b2_lc_lens_panel.html`, `./data/raw/source_texts/phase11/S208_samsung_us20160266447a1_lc_lens_panel.html`, `./data/raw/source_texts/phase11/S209_huawei_us12259598b2_optical_defocus_lens.html`, `./data/raw/source_texts/phase11/S215_olympus_us4756605a_lc_spectacles.html`, `./data/raw/source_texts/phase11/S216_casio_jp2011118168_lc_lens.html`, `./data/raw/source_texts/phase11/S217_jst_osaka_fresnel_lc_eyeglasses.html`, `./data/raw/source_texts/phase11/S218_osaka_fresnel_lc_lens_jstage.html`, `./data/processed/phase5_technology_dimensions.tsv`, `./data/processed/phase5_technology_dimension_matrix.tsv`, `./data/processed/phase5_technology_path_matrix.tsv`, `./data/processed/phase5_application_comparator_matrix.tsv`, `./data/processed/phase5_manufacturing_closure_checklist.tsv`, `./data/processed/phase5_manufacturing_process.tsv`, `./data/processed/phase6_company_survey.tsv`, `./data/processed/phase6_company_institute_timeline.tsv`, `./data/processed/phase6_searched_no_evidence.tsv`, `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, updated `./analysis/scripts/build_phase9_figures.py`, updated `./analysis/scripts/link_report_citations.py`, updated `./figures/captions.csv`, updated `./figures/licenses.csv`, updated `./data/metadata/phase8_media_license_register.tsv`, updated `./references.md`, updated `./research_log.md`, updated `./report.html`, updated `./agents.md`, updated `./plan.md` | Needs exact ANA style-spec clarification, material-level ANA metadata completion for the remaining cited sources, full external link check, broader backend license review, Apple/Meta/BOE/Samsung/Huawei/Japan official claim-chart/FTO review, deeper accessibility review, browser-controlled full-report visual QA, and release package |

### User Direction Track Record

This table is the `./plan.md`-level record of how the user directed substantive changes. It complements, but does not replace, `./data/metadata/phase11_session_ledger.tsv`.

| Date | User direction | Implementation summary | Affected files and artifacts | Tracking |
|---|---|---|---|---|
| 2026-05-23 | Keep only essential project files, then build a stricter structure around agents and plan | Created the project control structure, folder policy, phase workflow, output locations, and validation rules | `./agents.md`; `./plan.md`; `./README.md`; `./data/`; `./analysis/`; `./figures/`; `./assets/`; `./templates/` | Phase 1; Phase 2 |
| 2026-05-23 | Make the report Chinese, but keep backend docs mostly English | Set language policy: report-facing material in Simplified Chinese; backend control files mostly English | `./plan.md`; `./agents.md`; `./report.html` | Phase 2; Phase 11 |
| 2026-05-23 | Make the report closer to `寻乌调查`, not a polished memo | Added Xunwu-style writing rules, style checklist, and report-drafting protocol; began removing abstract memo style | `./plan.md`; `./agents.md`; `./data/metadata/phase11_xunwu_style_checklist.md`; `./data/metadata/rule_backcheck_xunwu_style_2026-05-23.md`; `./report.html` | P11-S01 |
| 2026-05-23 | Major chapters should not be split into small subsections by default | Added a report-structure rule that future chapter rewrites should use continuous investigative prose, with tables/figures/evidence blocks instead of routine nested subheadings | `./agents.md`; `./data/metadata/phase11_xunwu_style_checklist.md`; `./data/metadata/phase11_session_drafting_protocol.md`; `./data/metadata/rule_backcheck_major_chapter_no_subsections_2026-05-23.md`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S37 |
| 2026-05-23 | Do not show project phase mapping in the report; keep mapping internal | Removed visible phase-mapping labels from `./report.html` and moved traceability to internal metadata | `./report.html`; `./data/metadata/phase11_internal_section_mapping.md`; `./plan.md`; `./agents.md` | P11-S04 |
| 2026-05-23 | Search and read thoroughly; build a 100-200 source universe, not a tiny bibliography | Expanded source workflow, queue, registry, source-count rules, and source-vetting status; kept unread/blocked/candidate sources labeled | `./references.md`; `./research_log.md`; `./data/metadata/source_download_queue.tsv`; `./data/metadata/source_vetting_matrix.tsv`; `./data/metadata/source_inventory_targets.md`; `./plan.md`; `./agents.md` | Phase 3; Phase 4 |
| 2026-05-23 | Track status by subsection, not only by phase | Added the Substep Status table and H4 status blocks with `Status`, `Outputs`, and `Remaining blockers` | `./plan.md`; `./agents.md`; `./analysis/scripts/check_plan_substep_status.py` | Phase 1 audit |
| 2026-05-23 | Put output folder/location in status updates | Added output-path rule and validator; normalized plan output paths to include `./` or folder locations | `./plan.md`; `./agents.md`; `./analysis/scripts/check_plan_output_paths.py` | Phase 1 audit |
| 2026-05-23 | When a new rule is added, backcheck prior work | Added prevention/backcheck rules and dated backcheck artifacts for rule changes | `./agents.md`; `./plan.md`; `./data/metadata/rule_backcheck_phase11_plan_update_2026-05-23.md`; `./data/metadata/rule_backcheck_xunwu_style_2026-05-23.md`; `./data/metadata/rule_backcheck_ana_citation_format_2026-05-23.md`; `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md` | Phase 11 rule backchecks |
| 2026-05-23 | Require visual inspection of `report.html` | Added browser/visual QA rule and saved desktop/mobile visual checks after report edits | `./agents.md`; `./data/metadata/rule_backcheck_visual_html_2026-05-23.md`; `./data/metadata/visual_checks/`; `./plan.md` | Phase 11; 11.b |
| 2026-05-23 | Rework the first chapter around liquid-crystal principle and technology dimensions | Rewrote first section around principle, three dimensions, core questions, route checklist, main conclusion, and pending facts | `./report.html`; `./data/processed/phase5_technology_dimensions.tsv`; `./data/processed/phase5_technology_dimension_matrix.tsv`; `./data/processed/phase5_technology_path_matrix.tsv`; `./data/processed/phase5_manufacturing_closure_checklist.tsv`; `./plan.md` | P11-S09 to P11-S25 |
| 2026-05-23 | Use web-sourced figures instead of self-made principle/taxonomy figures | Added sourced Figure 1 and Figure 2 assets with backend license records | `./report.html`; `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`; `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`; `./assets/media/figures/`; `./figures/licenses.csv`; `./data/metadata/phase8_media_license_register.tsv` | P11-S08; P11-S16 |
| 2026-05-23 | Make manufacturing closure and manufacturing process standalone topics | Moved manufacturing closure out of route list and added a standalone manufacturing-process chapter | `./report.html`; `./data/processed/phase5_manufacturing_closure_checklist.tsv`; `./data/processed/phase5_manufacturing_process.tsv`; `./data/metadata/phase11_internal_section_mapping.md`; `./plan.md` | P11-S15; P11-S26 |
| 2026-05-23 | Convert references to ANA format | Updated citation generator, report reference appendix, citation index, and ANA validator while preserving internal numbered anchors | `./report.html`; `./analysis/scripts/link_report_citations.py`; `./analysis/scripts/check_ana_references.py`; `./data/processed/phase10_citation_index.tsv`; `./plan.md`; `./agents.md` | P11-S18; P11-S27 |
| 2026-05-23 | Remove visible `ANA:` keyword from each reference | Updated citation generator and validator so report-facing references keep ANA-formatted text but no longer print the `ANA:` prefix before every item | `./report.html`; `./analysis/scripts/link_report_citations.py`; `./analysis/scripts/check_ana_references.py`; `./data/metadata/rule_backcheck_remove_visible_ana_keyword_2026-05-23.md`; `./plan.md`; `./agents.md` | P11-S39 |
| 2026-05-23 | Remove report-facing Creative Commons/open-access/license prose | Removed license-clearance prose from captions and generated references; kept rights metadata in backend files | `./report.html`; `./analysis/scripts/link_report_citations.py`; `./agents.md`; `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`; `./research_log.md`; `./plan.md` | P11-S28 |
| 2026-05-23 | Remove report-facing internal source metadata from references | Cleaned generated reference entries so `./report.html` no longer shows internal source numbers, missing ANA fields, source type, read status, credibility notes, or license/reuse notes; kept metadata in backend artifacts | `./report.html`; `./analysis/scripts/link_report_citations.py`; `./analysis/scripts/check_ana_references.py`; `./data/processed/phase10_citation_index.tsv`; `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md`; `./data/metadata/visual_checks/report_clean_references_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_clean_references_desktop_cdp_crop.png`; `./plan.md`; `./agents.md` | P11-S34 |
| 2026-05-23 | ANA citations must be derived by reading the source material itself | Added material-reading rule, created a 71-reference ANA reading queue, and updated [196] with publisher/container from the BUAA page itself while leaving absent date/author unguessed | `./agents.md`; `./references.md`; `./report.html`; `./data/processed/phase10_citation_index.tsv`; `./data/metadata/phase10_ana_material_reading_queue.tsv`; `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md`; `./plan.md` | P11-S35 |
| 2026-05-23 | Strengthen ANA material-reading rule with completeness tracking | Added explicit preference for original publication/release surfaces and required backend material-reading status before any ANA entry can be treated as complete | `./agents.md`; `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S36 |
| 2026-05-23 | `plan.md` itself must track how the user directs modifications | Added this user-direction track record and a rule requiring future substantive user-directed changes to update it | `./plan.md`; `./agents.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S29 |
| 2026-05-23 | Add first-chapter conclusion comparing LC with Optotune, Varioptic/Corning, LirOptic, Alvarez, MEMS, and mechanical zoom at application level | Added an application-level comparator paragraph to the first-chapter conclusion, created a backend comparator matrix, and kept unsupported comparator routes as explicit source gaps | `./report.html`; `./data/processed/phase5_application_comparator_matrix.tsv`; `./data/metadata/phase11_session_ledger.tsv`; `./plan.md` | P11-S30 |
| 2026-05-23 | Move first-chapter manufacturing closure into the manufacturing-process chapter | Moved the manufacturing-closure subsection/table from Section 1 into Section 2 and renumbered the Section 2 subsections | `./report.html`; `./data/metadata/phase11_internal_section_mapping.md`; `./data/metadata/phase11_session_ledger.tsv`; `./plan.md` | P11-S31 |
| 2026-05-23 | Ensure the manufacturing-closure content is not left in Chapter 1 | Removed residual Chapter 1 manufacturing-closure wording and kept manufacturing-closure substance in Section 2 | `./report.html`; `./data/metadata/phase11_session_ledger.tsv`; `./plan.md` | P11-S32 |
| 2026-05-23 | Make Chapter 2 writing follow the style of Chapter 1 | Rewrote the Chapter 2 opening, manufacturing-closure lead-in, process lead-in, and evidence-tier heading toward the same concrete investigative style as Chapter 1 | `./report.html`; `./data/metadata/phase11_session_ledger.tsv`; `./plan.md` | P11-S33 |
| 2026-05-23 | Make Chapter 2 follow Chapter 1's no-subsection style | Removed all visible numbered subsection headings from Chapter 2 and kept it as continuous investigative prose with tables, conclusion block, and pending-fact block | `./report.html`; `./data/metadata/visual_checks/report_section2_no_subsections_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section2_no_subsections_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S40 |
| 2026-05-23 | Strengthen Chapter 2's main conclusion: production process is the prerequisite | Rewrote the Chapter 2 highlighted conclusion around the seven manufacturing closures, the difference between having an idea and being able to produce, and the need for a group/system platform | `./report.html`; `./data/metadata/visual_checks/report_section2_main_conclusion_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section2_main_conclusion_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S41 |
| 2026-05-23 | Rewrite later chapters in the Chapter 1/2 style without subsections | Removed visible `h3` subsection headings from Sections 3-9, final judgment, summary, and appendix; added focus-oriented main conclusions; made later large tables mobile-responsive | `./report.html`; `./data/metadata/visual_checks/report_later_no_subsections_section3_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_later_no_subsections_section3_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_later_no_subsections_ideal_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_later_no_subsections_ideal_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S42 |
| 2026-05-23 | Retitle and refocus Chapter 3 as research, not institution ranking | Changed Chapter 3 to `液晶镜片的研究`, rewrote the opening around optical-system versus material/device research backgrounds, and reordered the table as Kent State, UCF, BUAA, Laval, Durham/Edinburgh | `./report.html`; `./data/metadata/visual_checks/report_section3_research_rewrite_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_research_rewrite_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S43 |
| 2026-05-23 | Polish Chapter 3 opening away from machine-like placement language | Rewrote the second opening paragraph so it explains why the report first investigates two research roots, treats BUAA as the China entry, and keeps Laval/Durham/Edinburgh/CORDIS as source-side evidence rather than ranking institutions mechanically | `./report.html`; `./data/metadata/visual_checks/report_section3_opening_polish_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_opening_polish_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S44 |
| 2026-05-23 | Sharpen Chapter 3 conclusion around experience balance | Rewrote the Chapter 3 highlighted conclusion to say institutions with historical, institutional, and industrial experience are rare; Kent State is currently the most balanced, UCF is next, and Chinese universities/institutes mostly remain at the R&D stage | `./report.html`; `./data/metadata/visual_checks/report_section3_experience_conclusion_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_experience_conclusion_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S45 |
| 2026-05-23 | Reorder Chapter 4 company survey by year | Reworked Chapter 4 so companies are ordered by key public-evidence year: PixelOptics, LensVector, Himax/Liqxtal, Deep Optics, ImagineOptix/Meta, FlexEnable, IXI, then undated adjacent/comparator routes | `./report.html`; `./data/metadata/visual_checks/report_section4_chronological_company_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_chronological_company_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S46 |
| 2026-05-23 | Add Apple and Meta through patent evidence | Added Apple and Meta/Oculus as patent/FTO and problem-definition actors in Chapter 4, with downloaded patent snapshots and backend company/timeline records; kept the report judgment clear that patents are not productization evidence | `./report.html`; `./references.md`; `./data/raw/source_texts/phase11/S202_apple_us11221488b1_tunable_foveated_lens.html`; `./data/raw/source_texts/phase11/S203_apple_us12306472b1_passive_matrix_lens.html`; `./data/raw/source_texts/phase11/S204_meta_us10248001b1_hmd_lc_lens.html`; `./data/raw/source_texts/phase11/S205_meta_us11880113b2_hybrid_lc_lenses.html`; `./data/processed/phase6_company_survey.tsv`; `./data/processed/phase6_company_institute_timeline.tsv`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S47 |
| 2026-05-23 | Rename Chapter 4 to productization | Retitled Chapter 4 from `哪些公司真有东西` to `液晶镜片的产品化` in the report TOC, section heading, and internal mapping while keeping the year/company/patent evidence structure | `./report.html`; `./data/metadata/phase11_internal_section_mapping.md`; `./data/metadata/visual_checks/report_section4_productization_title_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_productization_title_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S48 |
| 2026-05-23 | Check BOE and Samsung for Chapter 4 | Added BOE and Samsung/Samsung Display as display-company patent/FTO and manufacturing-adjacent actors, with downloaded patent snapshots, references [206]-[208], company/timeline backend rows, and a report judgment that these patents are not eyewear shipment proof | `./report.html`; `./references.md`; `./research_log.md`; `./data/raw/source_texts/phase11/S206_boe_us12092919b2_lc_lens_display.html`; `./data/raw/source_texts/phase11/S207_samsung_us8279362b2_lc_lens_panel.html`; `./data/raw/source_texts/phase11/S208_samsung_us20160266447a1_lc_lens_panel.html`; `./data/processed/phase6_company_survey.tsv`; `./data/processed/phase6_company_institute_timeline.tsv`; `./data/metadata/visual_checks/report_section4_boe_samsung_mobile_boe_row_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S49 |
| 2026-05-23 | Check Huawei for Chapter 4 | Added Huawei as a Chinese system-company application-entry and patent actor, using the UESTC/Huawei Fresnel LC lens paper and Huawei optical-defocus LC lens patent; kept the report judgment clear that this is stronger application-definition evidence than BOE/Samsung but still not product shipment proof | `./report.html`; `./references.md`; `./research_log.md`; `./data/raw/source_texts/phase7_china/S197_uestc_huawei_fresnel_lc_lens.pdf`; `./data/raw/source_texts/phase11/S209_huawei_us12259598b2_optical_defocus_lens.html`; `./data/processed/phase6_company_survey.tsv`; `./data/processed/phase6_company_institute_timeline.tsv`; `./data/metadata/visual_checks/report_section4_huawei_desktop_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_huawei_mobile_row_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S50 |
| 2026-05-23 | Add searched-but-no-evidence list | Added a Chapter 4 negative-evidence table for companies/routes already searched where the materials do not support productization, shipment, customer, manufacturing, or clinical/regulatory claims; created a backend TSV so the distinction is auditable | `./report.html`; `./data/processed/phase6_searched_no_evidence.tsv`; `./data/metadata/visual_checks/report_section4_no_evidence_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_no_evidence_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S51 |
| 2026-05-23 | Rename report title to `液晶镜片调查` | Updated the browser title, visible report H1, and plan title from `液晶透镜调查` to `液晶镜片调查` | `./report.html`; `./plan.md`; `./data/metadata/visual_checks/report_title_lens_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_title_lens_mobile_cdp_crop.png`; `./data/metadata/phase11_session_ledger.tsv` | P11-S52 |
| 2026-05-23 | Clarify Chapter 4 chronological table by actor type | Rewrote the opening view before the Chapter 4 company table: the order follows key public-evidence time nodes, while company types are separated into direct LC-lens actors, manufacturing/display actors, product/platform/system actors, and adjacent comparators | `./report.html`; `./plan.md`; `./data/metadata/visual_checks/report_section4_actor_type_intro_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_actor_type_intro_mobile_cdp_crop.png`; `./data/metadata/phase11_session_ledger.tsv` | P11-S53 |
| 2026-05-23 | Make the Chapter 4 company-table framing concise | Compressed the Chapter 4 opening before the company table into three short points: time-node ordering, mixed company types, and the evidence threshold for productization | `./report.html`; `./plan.md`; `./data/metadata/visual_checks/report_section4_actor_type_intro_concise_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_actor_type_intro_concise_mobile_cdp_crop.png`; `./data/metadata/phase11_session_ledger.tsv` | P11-S54 |
| 2026-05-23 | Widen the Chapter 4 country/region column | Added a dedicated `company-table` layout and column group so the Chapter 4 `国家/地区` column is no longer squeezed on desktop while mobile keeps the card layout | `./report.html`; `./plan.md`; `./data/metadata/visual_checks/report_section4_country_width_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_country_width_mobile_cdp_crop.png`; `./data/metadata/phase11_session_ledger.tsv` | P11-S55 |
| 2026-05-23 | Reframe Chapter 4 opening around past 20 years of company attempts | Replaced the company-table opening with a single paragraph: many companies have directly or indirectly tried LC lenses over the past 20 years, from research spinouts, product/user routes, and manufacturing platforms, so the table enumerates them by public-evidence year | `./report.html`; `./plan.md`; `./data/metadata/visual_checks/report_section4_company_intro_past20_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_intro_past20_mobile_cdp_crop.png`; `./data/metadata/phase11_session_ledger.tsv` | P11-S56 |
| 2026-05-23 | Make the Chapter 4 country/region column three times wider | Expanded the desktop company table to 1320px and set `国家/地区` to 24.5%, producing an observed width of about 323px while preserving mobile card layout | `./report.html`; `./plan.md`; `./data/metadata/visual_checks/report_section4_country_width_triple_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_country_width_triple_mobile_cdp_crop.png`; `./data/metadata/phase11_session_ledger.tsv` | P11-S57 |
| 2026-05-23 | Continue adjusting the Chapter 4 Table 9 country/region column | Refined Table 9 by increasing the desktop `国家/地区` column to 30%, reducing neighboring columns, and preventing desktop country/region values from wrapping while preserving mobile card layout | `./report.html`; `./data/metadata/visual_checks/report_section4_country_width_refined_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_country_width_refined_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S60 |
| 2026-05-23 | Make every company in Table 9 read as a small section with a deeper title | Strengthened Table 9 company titles: company names are bold/deep on desktop, and in mobile card layout the company name moves to the top as the mini-section title with year/lead underneath | `./report.html`; `./data/metadata/visual_checks/report_section4_company_titles_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_titles_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S61 |
| 2026-05-23 | For every company above, introduce founding mode, financing stage, technology path, progress, success experience, and failure lesson in a `寻乌调查` voice | Rebuilt Table 9 as company mini-investigations: each row now has `公司/地区` and `调查内容`, and each company is written through the six requested lenses while explicitly separating visible evidence from missing proof | `./report.html`; `./data/metadata/visual_checks/report_section4_company_mini_sections_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_mini_sections_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S62 |
| 2026-05-23 | Set Table 9 country/region side to 40% | Changed the Table 9 `公司/地区` mini-section column to 40% and the investigation-content column to 60%; browser metrics confirmed desktop company-region width 528px of 1320px and mobile no horizontal overflow | `./report.html`; `./data/metadata/visual_checks/report_section4_company_region_40_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_region_40_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S63 |
| 2026-05-23 | Align Table 9 | Added a fixed label gutter for the six investigation fields in Table 9 so desktop `创立模式` through `失败教训` labels and body text align consistently; mobile keeps natural inline labels | `./report.html`; `./data/metadata/visual_checks/report_section4_table9_aligned_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_table9_aligned_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S64 |
| 2026-05-23 | Check and add Japan company lines | Added Japan to Chapter 4 through Olympus early LC spectacles patent, Casio blue-phase LC/focus-variable eyeglasses patent, and Osaka University/JST START large-aperture Fresnel LC variable-power eyeglasses project; kept them as patent/project/venture-aimed evidence, not productization proof | `./report.html`; `./references.md`; `./research_log.md`; `./data/metadata/source_download_queue.tsv`; `./data/raw/collection_manifest.tsv`; `./data/raw/source_texts/phase11/S215_olympus_us4756605a_lc_spectacles.html`; `./data/raw/source_texts/phase11/S216_casio_jp2011118168_lc_lens.html`; `./data/raw/source_texts/phase11/S217_jst_osaka_fresnel_lc_eyeglasses.html`; `./data/raw/source_texts/phase11/S218_osaka_fresnel_lc_lens_jstage.html`; `./data/processed/phase6_company_survey.tsv`; `./data/processed/phase6_company_institute_timeline.tsv`; `./data/processed/phase6_searched_no_evidence.tsv`; `./data/metadata/visual_checks/report_section4_japan_company_lines_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_japan_company_lines_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S65 |
| 2026-05-24 | Make Table 9 width consistent with the other tables | Removed the special 1320px full-bleed width from the Chapter 4 company table so Table 9 now uses the same正文容器 width as the other report tables while preserving its 40/60 internal columns and mobile card layout | `./report.html`; `./data/metadata/visual_checks/report_section4_table_width_consistent_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_table_width_consistent_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S66 |
| 2026-05-24 | Allow direct user edits to `./report.html` and reverse-sync them into backend structure and metadata | Added an HTML Reverse Sync workflow: user-edited HTML can be treated as report-facing input, then classified and reconciled back into plan, ledger, references, research log, source queue, processed tables, assets, figures, and audits as needed | `./agents.md`; `./plan.md`; `./data/metadata/rule_backcheck_html_reverse_sync_2026-05-24.md`; `./data/metadata/html_edit_snapshots/README.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S67 |
| 2026-05-24 | Add explicit rules to the direct HTML edit workflow | Hardened the reverse-sync workflow with rules to preserve user-edited HTML, classify changes before syncing, prevent old generated drafts from overwriting user edits, and route structural, citation, source, data, asset, and visual changes to the right backend files | `./agents.md`; `./data/metadata/html_edit_snapshots/README.md`; `./data/metadata/rule_backcheck_html_direct_edit_rules_2026-05-24.md`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S68 |
| 2026-05-24 | Update editor session target from `report_1.html` to `report.html` | Updated the active Pinegrow session config and backup session snapshots so direct HTML editing opens the canonical `./report.html` instead of stale `report_1.html` | `./pinegrow.json`; `./_pgbackup/`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S69 |
| 2026-05-25 | Make the three-dimension breakdown table scalable and toggleable | Converted the first chapter's three dimension tables into a controlled toggle panel with compact/standard/large scale buttons and expand/collapse controls; saved desktop and mobile visual checks | `./report.html`; `./data/metadata/visual_checks/report_dimension_toggle_desktop_fullviewport.png`; `./data/metadata/visual_checks/report_dimension_toggle_mobile_fullviewport.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S70 |
| 2026-05-25 | Focus on `./report_2.html` and make the three-dimension breakdown default hidden | Wrapped `./report_2.html`'s `三个维度拆解表` tables in a closed native `details` block so the table group is hidden by default, while leaving canonical `./report.html` untouched | `./report_2.html`; `./data/metadata/visual_checks/report_2_dimension_default_hidden_desktop.png`; `./data/metadata/visual_checks/report_2_dimension_default_hidden_mobile.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S71 |
| 2026-05-25 | Make `./report_2.html`'s `可查典型路线清单` default hidden as well | Wrapped the route-list paragraph and 表四 in a closed native `details` block so it follows the same default-hidden treatment as the three-dimension table group, while leaving canonical `./report.html` untouched | `./report_2.html`; `./data/metadata/visual_checks/report_2_dimension_route_default_hidden_desktop.png`; `./data/metadata/visual_checks/report_2_dimension_route_default_hidden_mobile.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S72 |
| 2026-05-25 | Harmonize `./report_2.html` manufacturing main-conclusion block | Removed the escaped `decision-highlight` HTML that had been rendered as a false H2 before Chapter 2, and normalized the real manufacturing `主要结论` block to the requested prose while leaving canonical `./report.html` untouched | `./report_2.html`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_harmonized_desktop_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_harmonized_mobile_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_block_desktop_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_block_mobile_cdp.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S73 |
| 2026-05-25 | Review and harmonize `./report_3.html` chapters, relations, and appearance | Reconciled the editor draft's TOC with its actual chapter set, added a chapter-relationship bridge, moved the technical judgment back into Chapter 1, made Chapter 2 start with its title, removed empty sections/figures and a stray figcaption wrapper, and visually checked desktop/mobile rendering | `./report_3.html`; `./data/metadata/visual_checks/report_3_harmonized_desktop_top_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_top_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_ch2_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_ch2_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_final_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_final_cdp.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S74 |
| 2026-05-25 | Fill missing table titles from Chapter 5 onward in `./report_3.html` | Added visible captions to all six untitled tables from Chapter 5, Chapter 6, and the final judgment section, numbered 表十二 through 表十七, while leaving canonical `./report.html` untouched | `./report_3.html`; `./data/metadata/visual_checks/report_3_table_titles_ch5_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch5_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch6_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch6_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_final_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_final_mobile_cdp.png`; `./plan.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S75 |
| 2026-05-23 | Separately analyze PixelOptics, IXI, BOE/Huawei, Meta/Apple, and Rokid/XREAL | Added five Chapter 4 company-group analysis paragraphs, added Rokid/XREAL to the searched-but-no-productization-evidence table, and recorded five new adjacent-AR sources [210]-[214] with local snapshots | `./report.html`; `./references.md`; `./research_log.md`; `./data/metadata/source_download_queue.tsv`; `./data/raw/collection_manifest.tsv`; `./data/processed/phase6_searched_no_evidence.tsv`; `./data/metadata/visual_checks/report_section4_company_group_analysis_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_group_analysis_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S58 |
| 2026-05-23 | Add table numbers to Chapter 3 and Chapter 4 tables | Added `表八` to the Chapter 3 research table and `表九`/`表十`/`表十一` to the three Chapter 4 productization tables, with desktop/mobile visual checks | `./report.html`; `./data/metadata/visual_checks/report_section3_table8_caption_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_table8_caption_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_table9_caption_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_table9_caption_mobile_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S59 |
| 2026-05-23 | Remove Section 2.5 | Deleted the `2.5 证据分三层` subsection so Chapter 2 moves directly from manufacturing-route fork to main conclusion and pending facts | `./report.html`; `./data/metadata/visual_checks/report_section2_remove_25_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section2_remove_25_desktop_cdp_crop.png`; `./plan.md`; `./data/metadata/phase11_session_ledger.tsv` | P11-S38 |

## Substep Status

| Substep | Status | Outputs | Remaining blockers |
|---|---|---|---|
| 1.a Confirm canonical structure | Complete; retroactively audited | Repository tree in `./plan.md`, folder skeleton under `./data/`, `./analysis/`, `./figures/`, `./assets/`, `./templates/` | None |
| 1.b Define folder responsibilities | Complete; retroactively audited | Folder policy in `./plan.md` and `./agents.md` | None |
| 1.c Create control files | Complete; retroactively audited | `./.gitignore`, `./README.md`, `./README-reproducibility.md` | None |
| 2.a Define readers and acceptance criteria | Complete for first pass; retroactively audited | Reader and acceptance criteria in `./plan.md` | May revise after user scope changes |
| 2.b Review Xunwu Investigation structure | Complete for first pass; retroactively audited | `./data/raw/source_texts/xunwudiaocha_12371_2026-05-23.pdf`, `./data/metadata/xunwudiaocha_12371_2026-05-23.json`, structure lessons in `./plan.md` | Reuse rights for source text must remain internal unless cleared |
| 2.c Define Chinese report sections and section template | Complete for first pass; retroactively audited | `./report.html`, `./data/metadata/phase2_architecture_wrapup.md` | May revise after evidence changes report structure |
| 3.a Run broad search | In progress; retroactively audited | `./data/metadata/source_inventory_1997_present.tsv`, `./data/metadata/source_inventory_1997_present.json`, `./data/metadata/source_download_queue.tsv` | Need more opened/read sources and deeper China-specific expansion |
| 3.b Log search work | In progress; retroactively audited; Phase 11 report-facing license-prose cleanup added as a process log | `./research_log.md` | Need continued top-result logging for new searches |
| 3.c Build candidate source list | In progress; Phase 7/8 source expansion, Phase 8 metric snapshots, and Phase 11 patent/source addenda added | `./references.md` with 218 entries, `./data/metadata/phase3_candidate_sources.json`, `./data/metadata/source_inventory_targets.md`, `./data/raw/source_texts/phase7_china/`, `./data/raw/source_texts/phase8_metrics/`, `./data/raw/source_texts/phase11/`, `./data/raw/collection_manifest.tsv` | Queue-derived references still need full vetting and most sources are not locally downloaded |
| 4.a Evaluate credibility | Started; Phase 7/8 China addendum and S201 figure-source vetting added | `./data/metadata/source_vetting_matrix.tsv` with 78 rows | Opened/read and promoted-source targets met; need deeper independent corroboration for company, patent, market, PixelOptics root cause, and China feasibility claims |
| 4.b Build references | Started; retroactively audited | `./references.md`, `./analysis/scripts/check_reference_registry.py` | Need more vetted notes for candidate entries |
| 4.c Mark central claims | Started; retroactively audited | `./data/metadata/central_claims_review.tsv` | Most central claims remain `draft_with_caveat` or `not_ready_for_central_claim` |
| 5.a Build glossary | Started; first pass drafted | `./data/processed/phase5_glossary.tsv` | Refine after full-text extraction |
| 5.b Map technical milestones | Started; first pass drafted, three-dimension section and first-chapter platform-selection main conclusion highlighted with GRIN/Fresnel electric-control eyeglass-priority conclusion, application-level comparator conclusion added, first-section three-dimension column framework with core-question rows added, Fresnel/diffractive merged into one spatial category, six-route checklist matrix created, manufacturing closure moved into Section 2, first-section `待核实事实` now follows the first-chapter conclusion, Section 2 manufacturing-process overview and backend process TSV added, the first-section route/metric tables plus Figure 2 are numbered, and the Figure 9-2/measurement-rubric interlude is removed from `./report.html` | `./data/processed/phase5_milestones.tsv`, `./data/processed/phase5_technology_routes.tsv`, `./data/processed/phase5_technology_dimensions.tsv`, `./data/processed/phase5_technology_dimension_matrix.tsv`, `./data/processed/phase5_technology_path_matrix.tsv`, `./data/processed/phase5_application_comparator_matrix.tsv`, `./data/processed/phase5_manufacturing_closure_checklist.tsv`, `./data/processed/phase5_manufacturing_process.tsv`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, updated `./report.html` | Need full text for S003, S019, S040, S164, patent-route mapping, and official comparator sources for Varioptic/Corning, Alvarez, MEMS, and mechanical zoom |
| 5.c Extract measurement methods | Started; first pass drafted | `./data/processed/phase5_measurement_methods.tsv` | Need normalized numeric metric dataset |
| 6.a Identify companies | Complete for first pass with detailed PixelOptics case study | `./data/processed/phase6_company_survey.tsv`, `./data/processed/phase6_pixeloptics_case_study.tsv`, updated `./report.html`, updated `./references.md`, updated `./research_log.md` | Needs customer/shipment evidence, current product status, official patent-family checks, PixelOptics court/IP-transfer records, and company-specific China expansion |
| 6.b Identify institutes | Complete for first pass | `./data/processed/phase6_institute_roster.tsv`, updated `./report.html`, updated `./references.md` | Needs NSFC/CNKI/CNIPA verification, sponsor confirmations, and Laval technology-transfer corroboration |
| 6.c Compare R&D models | Complete for first pass with detailed PixelOptics failure-loop model | `./data/processed/phase6_rd_models.tsv`, `./data/processed/phase6_company_institute_timeline.tsv`, `./data/processed/phase6_pixeloptics_case_study.tsv`, `./data/metadata/phase6_companies_institutes_rd_models.md`, updated `./report.html` | Needs more primary transaction documents, assignment/legal-status checks, and evidence separating demos from shipped products and failed product launches |
| 7.a Assess market and regulatory conditions | Complete for first pass | `./data/processed/phase7_china_feasibility_matrix.tsv`, `./data/metadata/phase7_china_company_feasibility.md`, `./data/raw/source_texts/phase7_china/`, updated `./report.html` | Needs CNIPA/FTO, official NSFC/CNKI, full standards texts, regulatory classification opinion, and customer/supplier evidence |
| 7.b Estimate resource requirements | Complete for first pass | `./data/processed/phase7_resource_plan.tsv`, updated `./report.html` | Needs real quotes for equipment, test labs, patent counsel, standards access, and customer pilots |
| 7.c Build risk checklist | Complete for first pass | `./data/processed/phase7_risk_checklist.tsv`, updated `./report.html` | Needs risk scoring updates after CNIPA, standards, customer, and measurement work |
| 8.a Create data schema | Complete for first pass; expanded for quantitative claims, standards/regulatory matrix, evidence gaps, figures, and citation index | `./data/schema.md`, `./data/metadata/phase8_collection_plan.tsv`, `./data/processed/phase8_quantitative_claims.tsv`, `./data/processed/phase8_standards_regulatory_matrix.tsv`, `./data/processed/phase8_evidence_gap_priority.tsv` | Need deeper full-text extraction and field data |
| 8.b Define measurement protocol | Complete for first pass; first extracted metric table created | `./data/metadata/phase8_measurement_protocol.md`, `./data/processed/phase8_metric_extraction_template.tsv`, `./data/processed/phase8_metric_extraction.tsv` | Need physical samples or partner measurement data for lab protocol execution |
| 8.c Collect data and media | Complete for first pass; metric source snapshots, backlog, one cleared MDPI Figure 1 report asset, and one cleared Nature Communications Figure 1 report asset created | `./data/raw/collection_manifest.tsv`, `./data/raw/source_texts/phase7_china/`, `./data/raw/source_texts/phase8_metrics/`, `./data/raw/source_texts/phase11/`, `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, `./data/metadata/phase8_media_license_register.tsv`, `./data/metadata/phase8_extraction_backlog.tsv`, `./data/metadata/phase8_customer_interview_protocol.md` | Customer/interview data not collected; standards full texts not procured; S038 download attempt failed; any external media beyond the two cleared report figures still needs explicit clearance |
| 9.a Implement reproducible analysis | Complete for first pass | `./analysis/scripts/build_phase9_figures.py`, `./data/processed/phase9_source_readiness_summary.tsv` | Need deeper datasets for market/cost/yield/customer/FTO analysis |
| 9.b Produce figures | Complete for first pass; route-strength and metric-coverage charts retired, leaving five report-facing generated charts | `./figures/generated/`, `./assets/media/figures/`, `./figures/captions.csv`, `./figures/licenses.csv`, `./data/processed/phase9_figure_manifest.tsv` | Need browser visual QA and future figures after richer data exists |
| 9.c Run reproducibility check | Complete for first pass | `./README-reproducibility.md`, regenerated `./figures/generated/`, regenerated `./figures/captions.csv`, regenerated `./figures/licenses.csv` | Need final release reproducibility pass after report freezes |
| 10.a Build report draft | Complete for first pass; TOC, Phase 8 data summary, Phase 9 figure section, internal reference appendix, Chinese narrative sections assembled, first-chapter three-dimension breakdown now uses toggleable scalable tables, Section 2 manufacturing-process overview now includes manufacturing closure, no visible subsection headings, and a strengthened manufacturing-first main conclusion; Section 3 is retitled/reframed as `液晶镜片的研究`, its opening prose has been polished away from mechanical placement language, and its conclusion now ranks experience balance as Kent State first, UCF second, China mostly R&D-stage; Section 4 company survey now follows key public-evidence chronology, explicitly says chronology is not ranking, distinguishes direct LC-lens actors from manufacturing/display actors and product/platform/system actors, includes Apple/Meta/BOE/Samsung/Huawei/Olympus/Casio/Osaka-JST lines as FTO/problem-definition/display-factory/application-entry/patent/project evidence, adds a searched-but-no-productization-evidence list, and now separately analyzes PixelOptics, IXI, BOE/Huawei, Meta/Apple, Japan, and Rokid/XREAL as bounded company groups; Sections 3-9, final judgment, summary, and appendix now use no-subsection continuous style with focus conclusions; and first-section `待核实事实` follows the first-chapter conclusion | `./report.html`, `./data/metadata/phase10_assembly_notes.md`, `./data/processed/phase6_searched_no_evidence.tsv` | Needs final editorial review, accessibility pass, visual QA, external link check, and publication decision |
| 10.b Manage report assets | Complete for first pass; route-strength and metric-coverage charts removed from report-facing assets and current report assets rechecked against local files and alt text | `./assets/media/figures/`, `./figures/generated/`, `./data/processed/phase9_figure_manifest.tsv`, `./data/processed/phase10_asset_manifest.tsv`, `./analysis/scripts/check_report_assembly.py`, `./templates/report_template.html` | Need remove any unused assets before publication if report changes; external media still blocked unless licensed |
| 10.c Link citations | Complete for first pass; internal report citations point to generated in-page reference anchors, 88 unique report citations are linked after the Japan addendum, and the report-facing appendix now emits clean ANA-formatted entries without visible ANA keyword or backend metadata fields | `./report.html`, `./references.md`, `./analysis/scripts/link_report_citations.py`, `./analysis/scripts/check_ana_references.py`, `./data/processed/phase10_citation_index.tsv`, `./data/processed/phase10_link_check.tsv`, `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md` | Need exact ANA style-spec clarification, missing author/date/container metadata in backend, and external URL/link validation before publication |
| 11.a Check licenses and links | Started narrowly for first-section sourced figures and patent addendum snapshots; MDPI Figure 1 and Nature Communications Figure 1 are recorded in backend license metadata, Apple/Meta/BOE/Samsung/Huawei patent pages are downloaded as cite-only local snapshots, and report-facing license-clearance prose was removed from captions/reference entries | `./figures/licenses.csv`, `./data/metadata/phase8_media_license_register.tsv`, `./data/raw/collection_manifest.tsv`, `./data/raw/source_texts/phase11/S202_apple_us11221488b1_tunable_foveated_lens.html`, `./data/raw/source_texts/phase11/S203_apple_us12306472b1_passive_matrix_lens.html`, `./data/raw/source_texts/phase11/S204_meta_us10248001b1_hmd_lc_lens.html`, `./data/raw/source_texts/phase11/S205_meta_us11880113b2_hybrid_lc_lenses.html`, `./data/raw/source_texts/phase11/S206_boe_us12092919b2_lc_lens_display.html`, `./data/raw/source_texts/phase11/S207_samsung_us8279362b2_lc_lens_panel.html`, `./data/raw/source_texts/phase11/S208_samsung_us20160266447a1_lc_lens_panel.html`, `./data/raw/source_texts/phase11/S209_huawei_us12259598b2_optical_defocus_lens.html`, `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`, updated `./references.md`, updated `./report.html` | Needs full-report external link check and broader backend media/license review before publication |
| 11.b Check accessibility | Started narrowly; visual HTML inspection rule added, Quick Look/Chrome desktop/mobile screenshots recorded, mobile overflow fixed, first-section figure/table captions added, pending-facts ending placement checked, manufacturing-process chapter checked, Chapter 2 no-subsection style checked, Chapter 2 main-conclusion rewrite checked, later-chapter no-subsection style and responsive tables checked, Chapter 3 research rewrite, opening polish, and experience conclusion checked, Chapter 4 chronological company table checked, Chapter 4 actor-type intro, Apple/Meta, BOE/Samsung, Huawei, and searched-but-no-evidence rows checked on desktop/mobile, ANA references checked in Chrome CDP crops, clean reference appendix rechecked after metadata removal, and first-chapter dimension-toggle tables checked on desktop/mobile | `./data/metadata/rule_backcheck_visual_html_2026-05-23.md`, `./data/metadata/visual_checks/report.html.png`, `./data/metadata/visual_checks/report_chrome_desktop.png`, `./data/metadata/visual_checks/report_chrome_mobile_emulated.png`, `./data/metadata/visual_checks/report_section4_actor_type_intro_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_actor_type_intro_mobile_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_no_evidence_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_no_evidence_mobile_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_huawei_desktop_row_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_huawei_mobile_row_cdp_crop.png`, `./data/metadata/visual_checks/report_clean_references_mobile_cdp_crop.png`, `./data/metadata/visual_checks/report_clean_references_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_dimension_toggle_desktop_fullviewport.png`, `./data/metadata/visual_checks/report_dimension_toggle_mobile_fullviewport.png` | Needs semantic accessibility review, full-report mobile readability pass, and broader caption/table review before publication |
| 11.c Finalize release package | Started as release-control scaffold; session-by-session drafting protocol, ledger, Xunwu-style checklist, internal section mapping, mandatory plan-update rule, user-direction track record, style backcheck, sourced first-section principle figure, web-sourced Figure 2, first-section table numbering, ANA citation-format rule, ANA-formatted references without visible ANA keyword, report-facing license-prose removal rule, report-facing source-metadata suppression rule, P11-S25 pending-facts placement entry, P11-S26 manufacturing-process chapter entry, P11-S27 ANA reference conversion entry and visible ANA-keyword removal entry, P11-S28 license-prose cleanup entry, P11-S29 user-direction tracking entry, P11-S34 clean-reference-metadata entry, P11-S40 Chapter 2 no-subsection entry, P11-S41 Chapter 2 manufacturing-conclusion entry, P11-S42 later-chapter no-subsection rewrite entry, P11-S43 Chapter 3 research-retitle entry, P11-S44 Chapter 3 opening-polish entry, P11-S45 Chapter 3 experience-conclusion entry, P11-S46 Chapter 4 chronological-company entry, P11-S47 Apple/Meta patent-company entry, P11-S48 Chapter 4 title entry, P11-S49 BOE/Samsung patent-company entry, P11-S50 Huawei patent-company entry, P11-S51 searched-but-no-evidence entry, P11-S52 title entry, and P11-S53 Chapter 4 actor-type intro entry added | `./data/metadata/phase11_session_drafting_protocol.md`, `./data/metadata/phase11_session_ledger.tsv`, `./data/metadata/phase11_xunwu_style_checklist.md`, `./data/metadata/phase11_internal_section_mapping.md`, `./data/metadata/rule_backcheck_phase11_plan_update_2026-05-23.md`, `./data/metadata/rule_backcheck_xunwu_style_2026-05-23.md`, `./data/metadata/rule_backcheck_phase11_session_drafting_2026-05-23.md`, `./data/metadata/rule_backcheck_ana_citation_format_2026-05-23.md`, `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`, `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md`, `./analysis/scripts/check_ana_references.py`, `./data/metadata/visual_checks/report_section4_actor_type_intro_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_actor_type_intro_mobile_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_no_evidence_desktop_cdp_crop.png`, `./data/metadata/visual_checks/report_section4_no_evidence_mobile_cdp_crop.png`, `./data/raw/source_texts/phase11/S206_boe_us12092919b2_lc_lens_display.html`, `./data/raw/source_texts/phase11/S207_samsung_us8279362b2_lc_lens_panel.html`, `./data/raw/source_texts/phase11/S208_samsung_us20160266447a1_lc_lens_panel.html`, `./data/raw/source_texts/phase11/S209_huawei_us12259598b2_optical_defocus_lens.html`, `./data/processed/phase6_company_survey.tsv`, `./data/processed/phase6_company_institute_timeline.tsv`, `./data/processed/phase6_searched_no_evidence.tsv`, updated `./analysis/scripts/link_report_citations.py`, updated `./references.md`, updated `./research_log.md`, updated `./report.html`, updated `./plan.md` | Needs missing ANA metadata/style-spec clarification, final link/backend-license/accessibility/visual review, Apple/Meta/BOE/Samsung/Huawei official claim-chart/FTO review, and frozen release package |
| 11.d Reverse-sync user-edited HTML | Started as workflow rule with explicit direct-edit preservation and classification rules; editor session config now points from `report_1.html` to canonical `./report.html`; `./report_2.html` now has its three-dimension table group and `可查典型路线清单` hidden by default, and its escaped manufacturing-conclusion H2 has been normalized back into a real `decision-highlight` block; `./report_3.html` now has a coherent eight-section editor-draft structure with matched TOC, bridge, visual checks, and all Chapter 5 onward tables captioned; no external user-edited HTML diff has been processed into canonical `./report.html` yet | `./agents.md`; `./plan.md`; `./pinegrow.json`; `./_pgbackup/`; `./report_2.html`; `./report_3.html`; `./data/metadata/visual_checks/report_2_dimension_default_hidden_desktop.png`; `./data/metadata/visual_checks/report_2_dimension_default_hidden_mobile.png`; `./data/metadata/visual_checks/report_2_dimension_route_default_hidden_desktop.png`; `./data/metadata/visual_checks/report_2_dimension_route_default_hidden_mobile.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_harmonized_desktop_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_harmonized_mobile_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_block_desktop_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_block_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_top_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_top_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_ch2_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_ch2_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_final_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_final_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch5_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch5_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch6_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch6_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_final_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_final_mobile_cdp.png`; `./data/metadata/rule_backcheck_html_reverse_sync_2026-05-24.md`; `./data/metadata/rule_backcheck_html_direct_edit_rules_2026-05-24.md`; `./data/metadata/html_edit_snapshots/README.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv` | Needs an actual post-WYSIWYG `./report.html` diff or clear user edit window before backend reconciliation can run; `./report_1.html`, `./report_2.html`, and `./report_3.html` remain separate non-identical editor files and were not promoted or deleted |

### Phase 1 — Repository Structure

Current status:

- Complete and backfilled into the status audit.
- Repository skeleton exists with `./data/`, `./analysis/`, `./figures/`, `./assets/`, `./templates/`, and `./private/` policy.
- Control files exist: `./README.md`, `./README-reproducibility.md`, `./.gitignore`, `./agents.md`, and `./plan.md`.
- New-rule backcheck requirement added to `./agents.md`; this turn backchecked the existing registry and phase-status files.
- Prevention rules added to `./agents.md`; this turn backchecked registry and plan structure again after adding them.
- Substep-status ledger added for all prior and planned subsections; this turn backchecked plan structure again after adding it.
- Output-folder rule added to `./agents.md`; this turn normalized `./plan.md` output fields to include folder/location and ran the output-path checker.
- No remaining blocker for the skeleton setup.

#### 1.a Confirm canonical structure

Status: Complete; retroactively audited
Outputs: Repository tree in `./plan.md`, folder skeleton under `./data/`, `./analysis/`, `./figures/`, `./assets/`, `./templates/`
Remaining blockers: None

Use this structure once artifact creation begins:

```text
.
├── agents.md
├── plan.md
├── README.md
├── README-reproducibility.md
├── report.html
├── references.md
├── research_log.md
├── data/
│   ├── raw/
│   ├── processed/
│   ├── metadata/
│   └── schema.md
├── analysis/
│   ├── scripts/
│   └── notebooks/
├── figures/
│   ├── generated/
│   ├── sourced/
│   ├── field_photos/
│   ├── captions.csv
│   └── licenses.csv
├── assets/
│   ├── css/
│   ├── js/
│   └── media/
├── templates/
└── private/
    ├── interviews/
    └── consent/
```

#### 1.b Define folder responsibilities

Status: Complete; retroactively audited
Outputs: Folder policy in `./plan.md` and `./agents.md`
Remaining blockers: None

- `./data/raw/` stores original files and raw measurement logs.
- `./data/processed/` stores cleaned files used for analysis.
- `./data/metadata/` stores source URLs, authors, licenses, access dates, and processing notes.
- `./analysis/` stores reproducible code and exploratory notebooks.
- `./figures/generated/` stores charts produced from analysis.
- `./figures/sourced/` stores external images only with license records.
- `./assets/` stores only files actually referenced by `./report.html`.
- `./private/` stores interviews and consent records and must stay outside version control.

#### 1.c Create control files

Status: Complete; retroactively audited
Outputs: `./.gitignore`, `./README.md`, `./README-reproducibility.md`
Remaining blockers: None

Create `./README.md`, `./README-reproducibility.md`, and `./.gitignore`.

Acceptance criteria:

- `./README.md` links to `./plan.md` and `./agents.md`.
- `./README-reproducibility.md` contains at least one command template for regenerating a future figure.
- `./.gitignore` excludes `./private/`, local environments, caches, and temporary files.

### Phase 2 — Report Architecture

Current status:

- Complete for the first research pass and backfilled into the status audit.
- `./report.html` contains the Chinese report architecture modeled on the Xunwu-style method.
- `./data/metadata/phase2_architecture_wrapup.md` records the architecture wrap-up.
- `./data/raw/source_texts/xunwudiaocha_12371_2026-05-23.pdf` and `./data/metadata/xunwudiaocha_12371_2026-05-23.json` record the Xunwu source used for structure review.
- The architecture may still change if source evidence forces a better section order.

#### 2.a Define readers and acceptance criteria

Status: Complete for first pass; retroactively audited
Outputs: Reader and acceptance criteria in `./plan.md`
Remaining blockers: May revise after user scope changes

Primary readers:

- Investors and corporate decision-makers.

Secondary readers:

- Researchers, product teams, and policy-adjacent readers.

Acceptance criteria:

- `./report.html` uses Chinese as the main narrative language.
- The full report has at least 20 vetted sources.
- The 3-day MVP has at least 8 vetted sources.
- All figures have captions, alt text, and license records.
- Any quoted interview material has consent records.

#### 2.b Review Xunwu Investigation structure

Status: Complete for first pass; retroactively audited
Outputs: `./data/raw/source_texts/xunwudiaocha_12371_2026-05-23.pdf`, `./data/metadata/xunwudiaocha_12371_2026-05-23.json`, structure lessons in `./plan.md`
Remaining blockers: Reuse rights for source text must remain internal unless cleared

Review the structure of `寻乌调查` before finalizing the report outline.

Key structural lessons to extract:

- Start from concrete questions, not abstract theory.
- Organize material by actors, places, activities, quantities, and relationships.
- Do not split major chapters into small subsections by default; carry bounded factual questions through connected paragraphs, tables, figures, or short inline lead sentences.
- Put collected facts and figures before interpretation.
- Use tables or list-like passages for names, categories, counts, prices, institutions, and relationships.
- Keep conclusions close to the evidence that supports them.
- Mark uncertainty directly instead of filling gaps with rhetoric.

Output of this substep:

- A short structure note that explains how the liquid crystal lens report will borrow this method without copying the original topic or wording.

#### 2.c Define Chinese report sections and section template

Status: Complete for first pass; retroactively audited
Outputs: `./report.html`, `./data/metadata/phase2_architecture_wrapup.md`
Remaining blockers: May revise after evidence changes report structure

Do not force a chapter-by-chapter imitation of `寻乌调查`. Borrow the underlying method: break the field into concrete objects and relations, then examine each one with names, dates, numbers, funding, organizations, products, and evidence strength. The structure should not merely copy the user's topics. It should order them by dependency: technical options, knowledge production, commercialization, R&D organization, market entry, China feasibility, evidence gaps, then action.

Central report problem:

- 液晶透镜是否已经形成值得投入、创业或产业化跟进的现实机会；如果有，入口在哪里，主要风险在哪里，哪些判断还不足以下？

Polished investigation structure:

| Order | Chinese report section | Subdivisions | Project phases used |
|---|---|---|---|
| 1 | 液晶透镜的技术沿革 | route taxonomy, key metrics, substitutes, maturity level, unresolved bottlenecks | Phase 5 |
| 2 | 液晶镜片的制造流程综述 | process stack, electrode/alignment/cell/fill/driver/metrology/reliability loop, source limits | Phases 5, 6, 8, 10, 11 |
| 3 | 液晶镜片的研究 | material/device research line, optical-system research line, China entry, source/IP side lines, continuity/funding/output checks | Phases 3, 4, 6 |
| 4 | 液晶镜片的产品化 | company roster, products, claims, patents, customers, revenue/production evidence | Phases 4, 5, 6 |
| 5 | 技术从学校到公司怎样走 | university-to-company paths, spinouts, licensing, joint labs, supplier/customer co-development, failure patterns | Phases 6, 7 |
| 6 | 样品到产品卡在哪里 | engineering gates, manufacturing gates, application pull, substitutes, qualification milestones | Phases 5, 6, 8, 9 |
| 7 | 在中国做，先查哪几件事 | entry choices, team/equipment/cost, domestic supply chain, IP/regulation, 12-18 month validation plan | Phase 7 |
| 8 | 还有哪些没有查清 | missing sources, missing experiments, missing interviews, license blockers, claim verification list | Phases 8, 9, 11 |
| 9 | 已经整理出来的数和图 | source counts, generated figures, chart limits, reproducibility notes | Phases 9, 10 |
| 10 | 什么样的公司能做成 | ideal company profile, necessary capabilities, disqualifying traits, next validation steps | Phases 10, 11 |
| 11 | 先说已经查到什么 | answer, confidence, blockers, next moves | Phases 2, 10, 11 |
| Appendix | 附录 | data, figures, source notes, licenses, reproducibility paths | All phases |

Use this Chinese section order in `./report.html`:

- 一、液晶透镜的技术沿革
- 二、液晶镜片的制造流程综述
- 三、液晶镜片的研究
- 四、液晶镜片的产品化
- 五、技术从学校到公司怎样走
- 六、样品到产品卡在哪里
- 七、在中国做，先查哪几件事
- 八、还有哪些没有查清
- 九、已经整理出来的数和图
- 最后判断：什么样的公司能做成
- 先说已经查到什么
- 附录：数据、图表、来源和许可
- 参考文献

Each body section should include:

- 本节问题
- 事实清单
- 表格或数字
- 来源和可信度
- 主要结论
- 待核实事实

### Phase 3 — Source Discovery

Current status:

- In progress and backfilled into the status audit.
- Raw OpenAlex inventory has 1,013 candidates covering 1997-2026.
- Actionable source queue has 218 rows and `./references.md` has 218 numbered entries.
- Current queue status is 5 previewed, 67 opened/read, 6 blocked, and 123 not read.
- Current downloaded/local source snapshots: 40 collection-manifest rows, including 13 Phase 7 China snapshots in `./data/raw/source_texts/phase7_china/`, 6 Phase 8 metric snapshots in `./data/raw/source_texts/phase8_metrics/`, and 18 Phase 11 source snapshots in `./data/raw/source_texts/phase11/`.
- `./analysis/scripts/check_reference_registry.py` passes against the current queue and bibliography.
- Phase 3 has met the 50-source opened/read target, but is not complete until China-specific expansion improves and the remaining queue is triaged.

#### 3.a Run broad search

Status: In progress; retroactively audited
Outputs: `./data/metadata/source_inventory_1997_present.tsv`, `./data/metadata/source_inventory_1997_present.json`, `./data/metadata/source_download_queue.tsv`
Remaining blockers: Need more opened/read sources and deeper China-specific expansion

Search academic databases, patent databases, standards bodies, vendor sites, and technical publications. Open and read the strongest sources rather than relying on search snippets.

Required channels:

- Google Scholar
- Semantic Scholar
- IEEE Xplore
- SPIE Digital Library
- SID / Display Week sources
- ACM Digital Library where AR/VR varifocal systems appear
- CNKI
- Google Patents
- Espacenet
- USPTO
- WIPO
- Vendor websites
- Institute websites
- Company datasheets and press releases
- Newspapers and trade press
- VC, M&A, startup, and market-report databases

Reading requirements:

- Open and read primary sources where available: paper pages or PDFs, patent records, company pages, datasheets, grant/project pages, and standards pages.
- Follow citation, inventor, assignee, grant, company, and acquisition leads when they affect the report structure.
- For each major report section, search academic, patent, company/vendor, and China-language sources unless the section clearly does not need one of those categories.

Depth targets:

- Phase 3 is not complete with only the initial 15 candidate references.
- Build a 100-200 item actionable source queue covering 1997-present before closing discovery.
- The queue must include multiple source types: peer-reviewed papers, SPIE/SID/IEEE/conference papers, patents, company pages, datasheets, press releases, grants/lab pages, newspapers/trade press, VC/M&A/startup reports, market reports, and China-language sources.
- Open/read at least 50 sources and record what each contributed.
- Promote at least 25 vetted sources for report use after reading.
- Keep the raw search inventory separately when broad APIs return more than 200 candidates.
- Track download/read status in `./data/metadata/source_download_queue.tsv`.

#### 3.b Log search work

Status: In progress; retroactively audited; Phase 11 report-facing license-prose cleanup added as a process log
Outputs: `./research_log.md`
Remaining blockers: Need continued top-result logging for new searches

Record date, query, channel, top results, and short relevance notes in `./research_log.md`.
For non-search corrections that affect report rules or evidence presentation, record a process-log entry without changing source counts.

Acceptance criteria:

- Record up to the top 20 relevant results for each query.
- Cover both Chinese and English keywords.
- Record paywalls and excluded items with reasons.
- Record which sources were opened/read and what evidence they contributed.
- Do not promote a source to `./references.md` from a search result alone.

#### 3.c Build candidate source list

Status: In progress; retroactively audited
Outputs: `./references.md` with 201 entries, `./data/metadata/phase3_candidate_sources.json`, `./data/metadata/source_inventory_targets.md`, `./data/raw/source_texts/phase7_china/`, `./data/raw/source_texts/phase8_metrics/`, `./data/raw/source_texts/phase11/`, `./data/raw/collection_manifest.tsv`
Remaining blockers: Queue-derived references still need full vetting

Create candidate entries before full vetting.

Candidate fields:

- title
- authors
- year
- url
- access_date
- source_type
- language
- inclusion_reason

Bibliography visibility requirements:

- When `./data/metadata/source_download_queue.tsv` is created or expanded, update `./references.md` in the same turn.
- `./references.md` must contain visible numbered entries for the actionable queue, not only the first manually written seed references.
- Queue-derived entries must include `queue_id`, `read_status`, source type, URL, access date, credibility note, and license caution.
- Queued references are candidates until vetted; numbering alone does not make them report-ready.
- Run `python3 analysis/scripts/check_reference_registry.py` after changing either the queue or `./references.md`.
- Do not mark Phase 3 as current if the reference count is lower than the queue count without a written exclusion reason.

### Phase 4 — Source Vetting

Current status:

- Started and backfilled into the status audit.
- First-pass cross-section vetting has expanded to 78 matrix rows.
- Use `./data/metadata/source_vetting_matrix.tsv` for source-level credibility and report-use decisions.
- Use `./data/metadata/central_claims_review.tsv` for claims that need two independent sources.
- Use `./data/metadata/phase4_vetting_protocol.md` for detailed source grading, promotion, and blocking rules.
- Use `./data/metadata/phase4_next_reading_queue.tsv` as the next 29-source read queue.
- Phase 4 has met the 50-source opened/read and 25-source promoted targets, but is not complete until China-specific vetting, patent legal-status checks, and PixelOptics root-cause records are stronger.
- Current queue status is 5 previewed, 67 opened/read, 6 blocked, and 123 not read.
- Current vetted/promoted count is 40 sources across `vetted_primary`, `vetted_primary_limited`, and `vetted_comparator`; company and secondary sources are separately usable only with caution.
- Remaining blocker: deepen China-specific sources, official patent/legal-status checks, and PixelOptics PACER/service/IP-transfer evidence.

#### 4.a Evaluate credibility

Status: Started; retroactively audited
Outputs: `./data/metadata/source_vetting_matrix.tsv` with 78 rows
Remaining blockers: Opened/read and promoted-source targets met; need China-specific vetting, official patent/legal-status checks, and PixelOptics root-cause evidence

Vetting criteria:

- Primary versus secondary source
- Peer review or patent authority
- Author or institution credibility
- Recency and relevance
- Reproducibility of method
- License and access status
- Conflicts of interest

Detailed rules:

- Grade each source as A, A-, B+, B, B-, C+, or C.
- Record a `vetting_status` for every opened source.
- Extract the exact claim supported by the source, not only the topic.
- Separate paper evidence, patent evidence, grant evidence, company claim, market signal, and reusable media.
- Mark blocked sources as blocked; do not cite them as read.
- Treat Google Patents legal status as a lead until checked against official patent-office records.
- Treat company pages and press releases as `company_claim_needs_corroboration` unless independently verified.
- Treat market reports as methodology leads unless their sample, data source, and method are visible.

#### 4.b Build references

Status: Started; retroactively audited
Outputs: `./references.md`, `./analysis/scripts/check_reference_registry.py`
Remaining blockers: Need more vetted notes for candidate entries

Create `./references.md` as the numbered source list.

Each entry should include:

- title
- contents
- url
- access_date
- source_type
- credibility_note
- license_note

Promotion rules:

- Promote `vetted_primary` sources into `./references.md` when they support a report section directly.
- Promote `vetted_primary_limited` sources with a caveat in the credibility note.
- Keep company, vendor, news, analyst, market-report, and database sources in the report only as claims, leads, or corroboration unless independently verified.
- Do not promote figures, photos, or tables for publication until license status is recorded.
- Keep the full source registry visible even when only a subset is vetted.
- Run `python3 analysis/scripts/check_reference_registry.py` before claiming Phase 4 status is updated.

#### 4.c Mark central claims

Status: Started; retroactively audited
Outputs: `./data/metadata/central_claims_review.tsv`
Remaining blockers: Most central claims remain `draft_with_caveat` or `not_ready_for_central_claim`

Claims requiring two independent sources include:

- Technical maturity of liquid crystal lenses
- Response time and optical-quality limits
- Commercial readiness
- Manufacturing barriers
- China market and regulatory feasibility

Claim decision states:

- `draft_with_caveat`: enough evidence for a cautious draft sentence, not a final conclusion.
- `draft_as_warning`: enough evidence to warn about uncertainty or weak proof.
- `not_ready_for_central_claim`: do not use as a conclusion.
- `ready_for_report`: only after at least two independent sources support the exact claim and contradictions have been checked.

Central claim checks:

- The two sources must be independent, not two copies of the same announcement.
- At least one source should be primary, peer-reviewed, official, or a patent/grant record.
- Company readiness requires more than product pages: look for customers, shipments, revenue, qualification, filings, or independent demonstrations.
- China feasibility requires separate CNKI, NSFC, CNIPA, company registry, standards, and supply-chain evidence.

### Phase 5 — Technology Landscape

Current status:

- Started and backfilled into the status audit.
- First-pass technology landscape is drafted.
- Use `./data/processed/phase5_glossary.tsv` for Chinese terminology.
- Use `./data/processed/phase5_technology_routes.tsv` for route taxonomy and `./data/processed/phase5_technology_dimension_matrix.tsv` / `./data/processed/phase5_technology_path_matrix.tsv` for the current three-dimension matrix and route checklist.
- Use `./data/processed/phase5_application_comparator_matrix.tsv` for the application-level comparator pressure test against Optotune, Varioptic/Corning, LirOptic, Alvarez, MEMS, and mechanical zoom.
- Use `./data/processed/phase5_measurement_methods.tsv` for metric extraction rules.
- Use `./data/processed/phase5_milestones.tsv` for the technical timeline.
- `./report.html` section `一、液晶透镜的技术沿革` has been updated in Chinese, with Figure 1/2 and first-section technology tables numbered; the manufacturing-closure table now lives in Section 2.
- After Phase 7/8 China expansion and Phase 11 Figure 2 source addition, the current queue status is 5 previewed, 67 opened/read, 6 blocked, and 123 not read.
- `./references.md` and `./research_log.md` have been regenerated/updated to reflect the Phase 5 source statuses and the S201 Figure 2 source.
- Phase 5 is not complete until numeric metrics are extracted from full texts and official comparator sources are added for Varioptic/Corning, Alvarez, MEMS, and mechanical zoom.

#### 5.a Build glossary

Status: Started; first pass drafted
Outputs: `./data/processed/phase5_glossary.tsv`
Remaining blockers: Refine after full-text extraction

Explain core terms in Chinese in the final report, with English terms retained where useful.

Expected topics:

- Liquid crystal lens
- Tunable focus
- Gradient-index lensing
- Electrode design
- Response time
- Aperture
- Optical power
- Aberration
- Polarization dependence

#### 5.b Map technical milestones

Status: Started; first pass drafted, three-dimension matrices, first-chapter application-level comparator judgment, numbered first-section route/metric tables, and Section 2 manufacturing-closure/process overview added
Outputs: `./data/processed/phase5_milestones.tsv`, `./data/processed/phase5_technology_routes.tsv`, `./data/processed/phase5_technology_dimensions.tsv`, `./data/processed/phase5_technology_dimension_matrix.tsv`, `./data/processed/phase5_technology_path_matrix.tsv`, `./data/processed/phase5_application_comparator_matrix.tsv`, `./data/processed/phase5_manufacturing_closure_checklist.tsv`, `./data/processed/phase5_manufacturing_process.tsv`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`
Remaining blockers: Need full text for S003, S019, S040, S164, patent-route mapping, and official comparator sources for Varioptic/Corning, Alvarez, MEMS, and mechanical zoom

Organize key papers, patents, and demonstrations by date, technical route, application, and measurable bottleneck.

#### 5.c Extract measurement methods

Status: Started; first pass drafted
Outputs: `./data/processed/phase5_measurement_methods.tsv`
Remaining blockers: Need normalized numeric metric dataset

Record how sources measure optical power, response time, transmission, aberration, aperture, and drive voltage.

### Phase 6 — Companies, Institutes, and R&D Models

Current status:

- Complete for first pass with detailed PixelOptics case study.
- Company survey, institute roster, R&D model comparison, and company-institute timeline now exist in `./data/processed/`.
- A dedicated PixelOptics case-study scaffold now exists in `./data/processed/phase6_pixeloptics_case_study.tsv`.
- Chinese report sections now include the inserted `二、液晶镜片的制造流程综述`; the former institute, company, and R&D-organization sections have shifted to `三`, `四`, and `五` in `./report.html`.
- Source registry was expanded during Phase 6 with the Himax 2017 Form 20-F Liqxtal acquisition source and the detailed PixelOptics addendum; Phase 7/8 expanded the registry to 200 entries, and Phase 11 added S201 for the sourced Figure 2.
- Phase 6 opened/read or updated S014, S033, S034, S039, S154, S157, S166, S167, S168-S187; S155 and S156 were marked blocked/access failure.
- The first-pass judgment is cautious: Phase 6 maps actors and organization models, and PixelOptics shows that product launch, partners, patents, awards, manufacturing tooling, and financing do not prove durable commercialization.

#### 6.a Identify companies

Status: Complete for first pass with detailed PixelOptics case study
Outputs: `./data/processed/phase6_company_survey.tsv`, `./data/processed/phase6_pixeloptics_case_study.tsv`, updated `./report.html`, updated `./references.md`, updated `./research_log.md`
Remaining blockers: Needs customer/shipment evidence, current company status, official patent-family checks, PixelOptics court/IP-transfer records, and company-specific China expansion

List companies working on liquid crystal lenses or adjacent tunable-optics products.

For each company, record:

- Product or technology claim
- Public datasheets or source materials
- Investor, partnership, or customer evidence
- Source quality
- Media license status

First-pass roster:

- LensVector
- Liqxtal / Himax
- FlexEnable
- ImagineOptix / Meta
- Deep Optics
- PixelOptics
- IXI
- LirOptic as adjacent/substitute route
- Optotune as non-LC comparator

#### 6.b Identify institutes

Status: Complete for first pass
Outputs: `./data/processed/phase6_institute_roster.tsv`, updated `./report.html`, updated `./references.md`
Remaining blockers: Needs NSFC/CNKI/CNIPA verification, sponsor confirmations, and Laval technology-transfer corroboration

List relevant universities, government labs, and industrial labs.

Record:

- Representative papers
- Projects or grants
- Open datasets
- Possible contact leads

First-pass institute nodes:

- UCF CREOL / College of Optics and Photonics
- BUAA Display and Imaging Lab
- Kent State AMLCI / CSU Sacramento / Reality Labs collaboration line
- University of Durham / University of Edinburgh / CORDIS INTAS consortium
- Universite Laval / COPL as LensVector-origin lead
- Meta, Apple, GoerTek, CSOT, and related industrial-sponsor leads from UCF/Kent records

#### 6.c Compare R&D models

Status: Complete for first pass with detailed PixelOptics failure-loop model
Outputs: `./data/processed/phase6_rd_models.tsv`, `./data/processed/phase6_company_institute_timeline.tsv`, `./data/processed/phase6_pixeloptics_case_study.tsv`, `./data/metadata/phase6_companies_institutes_rd_models.md`, updated `./report.html`
Remaining blockers: Needs more primary transaction documents, assignment/legal-status checks, and evidence separating demos from shipped products and failed product launches

Compare in-house R&D, university spinout, industry-academic collaboration, licensing, and contract manufacturing.

Central business claims require two independent sources.

First-pass R&D models:

- University-origin IP licensing
- Technology transfer waiting for industrial uptake
- Industry-sponsored academic R&D
- Strategic acquisition/internalization
- Platform manufacturing extension
- Application startup around one sharp pain
- Early product launch and failure loop
- Adjacent non-LC substitute pressure

### Phase 7 — China Company Feasibility

#### 7.a Assess market and regulatory conditions

Status: Complete for first pass
Outputs: `./data/processed/phase7_china_feasibility_matrix.tsv`, `./data/metadata/phase7_china_company_feasibility.md`, `./data/raw/source_texts/phase7_china/`, updated `./report.html`, updated `./references.md`, updated `./research_log.md`
Remaining blockers: Needs CNIPA/FTO, official NSFC/CNKI checks, full standards texts, regulatory classification opinion, supplier quotes, and customer pilots

Analyze conditions relevant to founding a liquid crystal lens company in China.

First-pass conclusion:

- A China liquid crystal lens company is plausible, but not first as a consumer prescription autofocus-eyewear brand.
- The better first path is a component or subsystem company for professional customers: XR/near-eye display modules, industrial imaging, optical inspection, microscope/calibration, or similar fields.
- China-specific evidence now includes standards metadata, regulatory classification logic, BUAA project/profile evidence, Himax/Liqxtal current corporate evidence, China prototype papers, and China patent leads.
- Standards and regulatory work must separate ordinary eyewear quality, electronic-product safety, and possible medical-device classification.
- Patent/FTO risk increased after China patent leads were added; it cannot be treated as a later legal cleanup item.

Topics covered:

- Target applications
- Supply-chain dependencies
- Talent and lab requirements
- IP and licensing risks
- Standards and certification
- Manufacturing scale-up barriers

#### 7.b Estimate resource requirements

Status: Complete for first pass
Outputs: `./data/processed/phase7_resource_plan.tsv`, updated `./report.html`
Remaining blockers: Needs real quotes for equipment, test labs, patent counsel, standards access, institute access, and customer pilots

Give high-level estimates for team composition, equipment, development timeline, and early validation milestones.

First-pass resource workstreams:

- Optical architecture and route choice
- LC cell and process development
- Metrology and data system
- Driver and firmware
- Mechanical package and reliability
- IP and FTO
- Standards and regulatory
- Customer discovery and pilots
- Finance and operating cadence

The 12-18 month milestone is not a factory. It is repeatable samples, source-backed metrics, FTO/standards clarity, and signed customer evaluation.

#### 7.c Build risk checklist

Status: Complete for first pass
Outputs: `./data/processed/phase7_risk_checklist.tsv`, updated `./report.html`
Remaining blockers: Needs rescoring after CNIPA, standards, customer, supplier, and measurement work

Separate risks into technical, commercial, regulatory, IP, supply-chain, and fundraising categories.

First-pass highest-risk items:

- Technical route not closing across aperture, optical power, haze, response, voltage, and polarization.
- Consumer eyewear launch before reliability, fitting, service, and classification are closed.
- Blocking patents across BOE, Liqxtal/Himax, PixelOptics successor assets, LensVector, UCF, and other families.
- Missing standards beyond ordinary eyewear.
- No paid customer pilot or written customer test protocol by month 12.

### Phase 8 — Data Design and Collection

#### 8.a Create data schema

Status: Complete for first pass; expanded after Phase 9/10 assembly
Outputs: `./data/schema.md`, `./data/metadata/phase8_collection_plan.tsv`, `./data/processed/phase8_quantitative_claims.tsv`, `./data/processed/phase8_standards_regulatory_matrix.tsv`, `./data/processed/phase8_evidence_gap_priority.tsv`
Remaining blockers: Need 80+ full-text metric rows, standards full texts, customer fieldwork, CNIPA/FTO, and full source extraction

Write `./data/schema.md` before analysis starts.

Schema now covers:

- source registry
- source vetting
- central claims
- technical metrics
- company evidence
- institute grants
- R&D models
- China feasibility
- resource plan
- risk checklist
- media assets
- raw manifest
- quantitative claims
- standards/regulatory matrix
- evidence-gap priorities
- Phase 9 figure manifest
- Phase 10 citation index

Core fields now include `record_id`, `dataset`, `title`, `contents`, `source_ids`, `reference_numbers`, `raw_location`, `access_date`, `evidence_type`, `credibility_tier`, `claim_scope`, `limitations`, `license_note`, and `review_status`.

#### 8.b Define measurement protocol

Status: Complete for first pass; first metric extraction table created
Outputs: `./data/metadata/phase8_measurement_protocol.md`, `./data/processed/phase8_metric_extraction_template.tsv`, `./data/processed/phase8_metric_extraction.tsv`
Remaining blockers: Need physical samples or partner measurement data for lab protocol execution; literature metrics still need full-text extraction and normalized conditions

Specify instruments, calibration, repeat count, environmental conditions, and QC rules.

Protocol covers:

- literature extraction rules
- required route metrics
- sample identification
- calibration and environmental conditions
- wavefront/optical power measurement
- response-time measurement
- haze/transmittance/efficiency measurement
- imaging quality measurement
- reliability screens
- quality flags and report-readiness gates

#### 8.c Collect data and media

Status: Complete for first pass; two external report figures cleared with attribution
Outputs: `./data/raw/collection_manifest.tsv`, `./data/raw/source_texts/phase7_china/`, `./data/raw/source_texts/phase8_metrics/`, `./data/raw/source_texts/phase11/`, `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`, `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`, `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, `./data/metadata/phase8_media_license_register.tsv`, `./data/metadata/phase8_extraction_backlog.tsv`, `./data/metadata/phase8_customer_interview_protocol.md`, `./data/processed/phase8_metric_extraction.tsv`, `./data/processed/phase8_quantitative_claims.tsv`
Remaining blockers: External media beyond MDPI Figure 1 and Nature Communications Figure 1 is not cleared; customer/interview data not collected; standards full texts not procured; S038 timed out

Put raw files in `./data/raw/`, processed files in `./data/processed/`, and media-license records in `./data/metadata/` or `./figures/licenses.csv`.

Do not publish interview or consent material without approval.

Current collection status:

- Phase 7 source snapshots S188-S200 are saved in `./data/raw/source_texts/phase7_china/`.
- Phase 8 metric-source snapshots S005, S028, S161, S162, S163, and S165 are saved in `./data/raw/source_texts/phase8_metrics/`.
- Source hashes and license notes are recorded in `./data/raw/collection_manifest.tsv`; it now has 20 rows.
- `./data/metadata/phase8_media_license_register.tsv` explicitly blocks external media publication until cleared.
- `./data/processed/phase8_metric_extraction.tsv` contains 22 first-pass metric rows from S019, S028, S029, S030, S161, S165, S191, S192, S195, S197, and S198.
- `./data/processed/phase8_quantitative_claims.tsv` contains 16 source-count, company, PixelOptics, standards, and institute numeric claim rows.
- `./data/processed/phase8_standards_regulatory_matrix.tsv` contains 10 standards/regulatory rows.
- `./data/processed/phase8_evidence_gap_priority.tsv` contains 8 prioritized gaps.

### Phase 9 — Analysis and Figure Production

#### 9.a Implement reproducible analysis

Status: Complete for first pass
Outputs: `./analysis/scripts/build_phase9_figures.py`, `./data/processed/phase9_source_readiness_summary.tsv`, `./data/metadata/phase9_analysis_notes.md`
Remaining blockers: Need deeper datasets for market size, cost, yield, customer adoption, FTO, and regulatory timing

Create scripts or notebooks in `./analysis/` to process data and regenerate figures.

#### 9.b Produce figures

Status: Complete for first pass
Outputs: `./figures/generated/`, `./assets/media/figures/`, `./figures/captions.csv`, `./figures/licenses.csv`, `./data/processed/phase9_figure_manifest.tsv`
Remaining blockers: Need browser visual QA and future figures after customer, cost, FTO, and standards data exist

Save generated charts to `./figures/generated/`.

Current first-pass figure set:

- `./figures/generated/phase9_source_funnel.svg`
- `./figures/generated/phase9_rd_timeline.svg`
- `./figures/generated/phase9_risk_heatmap.svg`
- `./figures/generated/phase9_china_path_matrix.svg`
- `./figures/generated/phase9_ideal_company_loop.svg`

Each figure must include:

- Caption
- Alt text
- Source or data reference
- License note
- Method note
- Uncertainty or sample size where applicable

#### 9.c Run reproducibility check

Status: Complete for first pass
Outputs: `./README-reproducibility.md`, regenerated `./figures/generated/`, regenerated `./figures/captions.csv`, regenerated `./figures/licenses.csv`
Remaining blockers: Need final release reproducibility pass after report freezes

Record each core figure's regeneration command in `./README-reproducibility.md`.

### Phase 10 — HTML Assembly

Current status:

- Complete for first pass and backfilled into the status audit.
- `./report.html` has the full Chinese report skeleton from Phase 2, substantive Phase 5 and Phase 6 sections, first-pass Phase 7 China feasibility, expanded Phase 8 evidence-gap/data-collection section, Phase 9 analysis/figures section, report table of contents, and generated ANA-formatted in-page reference appendix without visible ANA keyword.
- `./report.html` now includes `二、液晶镜片的制造流程综述` as a standalone chapter after the technology-history section; downstream numbered chapters were shifted by one.
- In `./report.html`, the first-section `待核实事实` block now appears directly after the first-chapter conclusion, while manufacturing closure has moved into Section 2.
- Generated Phase 9 SVG figures are embedded from `./assets/media/figures/`.
- Report citations have been converted into internal reference anchors by `./analysis/scripts/link_report_citations.py`; the generated reference appendix now emits clean ANA-formatted entries without the visible `ANA:` keyword and records missing author/date/container fields in `./data/processed/phase10_citation_index.tsv`.
- ANA reference output is checked by `./analysis/scripts/check_ana_references.py`.
- Report assets and internal links are checked by `./analysis/scripts/check_report_assembly.py`, with output tables in `./data/processed/phase10_asset_manifest.tsv` and `./data/processed/phase10_link_check.tsv`.
- The remaining assembly work is external link fetching/checking, accessibility review beyond alt text, license review, missing ANA metadata/style-spec clarification, final reference polish, and browser visual QA.
- HTML assembly is not publication-complete until Phase 11 confirms links, licenses, accessibility, and release packaging.

#### 10.a Build report draft

Status: Complete for first pass; TOC, Phase 8/9 expansion, generated figures, ANA-formatted in-page reference appendix embedded without visible ANA keyword, Section 2 manufacturing-process chapter added with manufacturing closure and a strengthened manufacturing-first conclusion, and first-section `待核实事实` placed after the first-chapter conclusion
Outputs: `./report.html`; `./data/metadata/phase10_assembly_notes.md`
Remaining blockers: Final editorial review, accessibility checks, browser visual QA, external link checks, and publication license checks

Assemble Chinese narrative, citations, figures, tables, and appendices into `./report.html`.

Latest Chapter 4 report edit: P11-S54 compressed the company-table opening into a concise time-node/company-type/evidence-threshold frame in `./report.html`.

Latest Chapter 4 layout edit: P11-S55 widened the `国家/地区` column in the company table through a dedicated `company-table` colgroup and desktop column widths.

Latest Chapter 4 prose edit: P11-S56 replaced the company-table opening with a past-20-years framing around research spinouts, product/user entrants, and manufacturing-platform actors.

Latest Chapter 4 layout edit: P11-S57 made the desktop `国家/地区` column about three times wider, measured at about 323px in the browser visual check.

Latest Chapter 4 table-width edit: P11-S60 refined Table 9 again by increasing desktop `国家/地区` to 30%, measuring the column at about 396px, and keeping mobile `scrollWidth=390`.

Latest Chapter 4 company-title edit: P11-S61 made every Table 9 company row read more like a small section by deepening the company title; on mobile, the company name is now the first line of each card.

Latest Chapter 4 company-mini-section edit: P11-S62 rebuilt Table 9 into company mini-investigations with six fixed lenses for every company: founding mode, financing stage, technology path, progress, success experience, and failure lesson.

Latest Chapter 4 Table 9 width edit: P11-S63 set the `公司/地区` mini-section column to 40% and the investigation-content column to 60%; desktop metrics measured 528px / 791px on a 1320px table, and mobile kept `scrollWidth=390`.

Latest Chapter 4 Table 9 alignment edit: P11-S64 added a fixed desktop label gutter for the six investigation fields, measuring 77.76px label width with mobile reset to natural inline labels.

Latest Chapter 4 Japan addendum: P11-S65 added Olympus, Casio, and Osaka University/JST START as Japan patent/project/venture-line evidence and kept missing productization proof explicit; desktop/mobile visual checks show Table 9 still has no horizontal overflow.

Latest Chapter 4 Table 9 width consistency edit: P11-S66 removed the special full-bleed width from Table 9 so it now matches other table widths; desktop metrics show Table 9 and Table 10 both at 900px, and mobile metrics show both at 350px with `scrollWidth=390`.

Latest Chapter 4 company-group edit: P11-S58 added separate analysis of PixelOptics, IXI, BOE/Huawei, Meta/Apple, and Rokid/XREAL; Rokid/XREAL are explicitly treated as adjacent AR-glasses speculation, not LC-lens productization evidence.

Latest table-caption edit: P11-S59 added visible captions `表八` through `表十一` to the Chapter 3 research table and Chapter 4 productization tables.

#### 10.b Manage report assets

Status: Complete for first pass; route-strength chart removed and current report assets rechecked against local files and alt text
Outputs: `./assets/media/figures/`; `./figures/generated/`; `./data/processed/phase9_figure_manifest.tsv`; `./data/processed/phase10_asset_manifest.tsv`; `./analysis/scripts/check_report_assembly.py`; `./templates/report_template.html`
Remaining blockers: Need final unused-asset check before publication if report changes; external media remains blocked unless license metadata is cleared

Place only files actually referenced by `./report.html` in `./assets/`.

Keep research originals in `./figures/` or `./data/`.

#### 10.c Link citations

Status: Complete for first pass; internal citations point to generated in-page reference anchors, the report-facing reference appendix emits clean ANA-formatted entries without visible ANA keyword or backend metadata fields, and [196] now uses material-read publisher/container metadata
Outputs: `./report.html`; `./references.md`; `./analysis/scripts/link_report_citations.py`; `./analysis/scripts/check_ana_references.py`; `./data/processed/phase10_citation_index.tsv`; `./data/metadata/phase10_ana_material_reading_queue.tsv`; `./data/processed/phase10_link_check.tsv`; `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md`; `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md`
Remaining blockers: Need exact ANA style-spec clarification, material-level ANA metadata completion for remaining cited references, and external URL/link validation before publication

Every important fact and judgment should link to numbered entries in `./references.md` during drafting. Publication-facing references now omit the literal `ANA:` label while preserving internal numbered anchors for source traceability; before publication, fill missing metadata or obtain the exact ANA style specification.

### Phase 11 — Review and Release

Current status:

- Started as the control phase for session-by-session report drafting and final review.
- No duplicate Phase 11 was added because `./plan.md` already had `### Phase 11 — Review and Release`.
- `./data/metadata/phase11_session_drafting_protocol.md` now defines the per-session workflow: target section, evidence read, narrow draft, claim check, citation/link regeneration, visual check, ledger update, and plan update.
- `./data/metadata/phase11_session_ledger.tsv` now records each drafting session's target section, evidence inputs, draft outputs, citation status, visual-check status, validators, unresolved questions, and next action.
- `./plan.md` now keeps a visible `User Direction Track Record` table for substantive user-directed changes, so the main plan records not only phase status but how the user directed each modification.
- `./data/metadata/rule_backcheck_phase11_session_drafting_2026-05-23.md` records the rule backcheck for the new session-drafting workflow.
- `./data/metadata/rule_backcheck_phase11_plan_update_2026-05-23.md` records the rule that every Phase 11 report-writing edit must update `./plan.md` in the same turn.
- `./data/metadata/phase11_xunwu_style_checklist.md` and `./data/metadata/rule_backcheck_xunwu_style_2026-05-23.md` record the correction after the user found the current report too far from `寻乌调查`.
- `./data/metadata/rule_backcheck_ana_citation_format_2026-05-23.md` records the rule that final report-facing citations and bibliography must use ANA format; `./analysis/scripts/link_report_citations.py` now generates ANA-formatted reference entries without a visible `ANA:` prefix while keeping numbered anchors as drafting traceability.
- `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md` records the follow-up rule that internal source numbers, missing-field lists, source type/read status, credibility notes, and license/reuse notes stay out of `./report.html`.
- `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md` records the rule that ANA fields must be taken from the material itself, preferably from the closest original publication/release surface; `./data/metadata/phase10_ana_material_reading_queue.tsv` tracks the 71 report-cited sources that need material-level ANA review and completeness status.
- `./report.html` title, opening framing, table of contents labels, and first-level section headings have been corrected once to reduce polished memo style.
- The governing question and 200-source evidence-boundary paragraphs were moved from the opening header to the end of the report body before appendices, per user instruction.
- The `先说已经查到什么` section was also moved from the opening to the end of the report body, before the final evidence-boundary note and appendices.
- Visible `对应计划阶段` labels were removed from `./report.html`; section-to-phase traceability now lives in `./data/metadata/phase11_internal_section_mapping.md`.
- First section now opens with a middle-school-level liquid-crystal principle explanation and a sourced MDPI Figure 1 image, `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`, with attribution/license metadata recorded.
- First section now includes Figure 2, `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`, sourced from Nature Communications Figure 1 in S201/[201], to show refractive, Fresnel/diffractive, and metasurface lens categories.
- Report-facing captions and generated reference entries no longer carry Creative Commons/open-access/license-clearance prose; those details remain in backend license metadata and rule backcheck `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`.
- First-section technology tables now use visible Chinese captions from `表一` through `表五`, covering spatial dimension, control dimension, material dimension, route checklist, and key metrics; `表六` is the manufacturing-closure table in Section 2.
- First section now frames technology options through three dimensions: spatial distribution, control/write-in mode, and material system; Fresnel and diffractive are merged into one spatial category, PB/geometric phase is treated as control/write-in, each dimension matrix has a visible `核心问题` row, the route table excludes manufacturing closure as a path, and the manufacturing-closure checklist is now placed in Section 2 through `./data/processed/phase5_manufacturing_closure_checklist.tsv`.
- The three-dimension section now has highlighted judgment boxes: for eyeglass or near-eye tunable-focus use, the first route to investigate is GRIN electric control or Fresnel/diffractive segmented-phase electric control, backed by a robust material and packaging platform; fixed-profile or prewritten-profile approaches remain secondary unless they can answer chromatic aberration, off-axis aberration, polarization efficiency, user variation, and batch calibration.
- The former `第一轮路线筛选口径` wording in `./report.html` has been clarified as `平台选择的第一轮技术判断`: it is the chapter's technical judgment about platform priority, not a literature-screening path or a hard exclusion rule for later company/institute research.
- Visible report headings using the old summary-judgment label have been removed; the first chapter keeps only the highlighted `主要结论` block for the user's platform-selection judgment.
- First-section route list was redone in `./report.html` and `./data/processed/phase5_technology_path_matrix.tsv`: six routes are listed, while fast-response materials and manufacturing closure are treated as cross-route filters rather than standalone routes.
- The standalone route-strength and metric-coverage figures were removed from `./report.html`; `./analysis/scripts/build_phase9_figures.py` now retires `F9-02` and `F9-03`, and `./data/processed/phase9_figure_manifest.tsv` now lists five report-facing generated SVG charts.
- The `测量口径` section was removed from the first chapter; the highlighted `主要结论` block now carries the platform-selection judgment directly. Chrome DevTools Protocol checks show `innerWidth=390` and `scrollWidth=390` for the mobile conclusion crop after the narrow-table CSS fix.
- The first-section `待核实事实` list now follows the first-chapter conclusion, and the manufacturing-closure discussion has moved into Section 2 so the first chapter stays focused on technology routes.
- A standalone report chapter `二、液晶镜片的制造流程综述` now maps seven manufacturing steps from design transfer through reliability/service loop and records the backend process table in `./data/processed/phase5_manufacturing_process.tsv`.
- Chapter 2 now follows the Chapter 1/no-subsection style: visible `2.x` subheadings were removed, while the chapter keeps continuous investigative prose, table captions, the highlighted main conclusion, and the pending-facts block.
- Chapter 2's highlighted `主要结论` now states that production process is the prerequisite, sample existence is not enough, having an idea and being able to produce are two different things, and the needed company form is a group/system platform spanning materials, process, equipment, testing, drive, quality, customers, and service.
- The first-section framework and path tables use a responsive mobile layout after visual QA showed ordinary five-column tables were unreadable on narrow screens; Quick Look, Chrome desktop, and Chrome mobile-emulation screenshots were refreshed.
- The replacement triggered a visual pass: Quick Look, Chrome desktop, and Chrome mobile-emulation screenshots were refreshed under `./data/metadata/visual_checks/`; a CSS box-sizing fix was added after the first mobile screenshot exposed horizontal overflow.
- `./report.html` reference entries now show only clean citation lines and URL links, without the visible `ANA:` keyword; internal source numbers, missing-field notes, source type/read status, credibility notes, and license/reuse notes stay in backend metadata. Entry [196] now includes `Research Field / Research Project, Display and Imaging Laboratory` after reopening the BUAA source page; author and publication date remain missing because the page does not visibly provide them.
- The `User Direction Track Record` table now backfills major user directives from structure, Xunwu style, major-chapter no-default-subsection rule, source depth, visual QA, first-section technology rewrite, manufacturing chapter, ANA references, report-facing license prose, application-level comparison, and manufacturing-closure placement.
- The first-chapter conclusion now includes the user's application-level comparator pressure test: LC should be compared against Optotune, Varioptic/Corning, LirOptic, Alvarez, MEMS, and mechanical zoom by application entry, not by abstract tunability.
- Section 1 no longer contains the term `制造闭环`; the full manufacturing-closure discussion is kept in Section 2.
- Sections 3-9, final judgment, summary, and appendix now follow the no-subsection style: each section keeps the main `h2`, removes visible `h3` subsection titles, and uses direct focus paragraphs, tables, figures, and highlighted conclusions.
- The first-chapter `三个维度拆解表` now uses a controlled toggle panel: 表一、表二、表三 can be expanded/collapsed, and the reader can switch compact, standard, or enlarged table density without changing the report text or citations.
- HTML Reverse Sync is now a Phase 11 workflow: after the user directly edits `./report.html`, the agent compares and classifies the HTML diff, then reconciles the affected plan, ledger, references, research log, source queue, processed data, assets, figures, and audits without overwriting the user-edited report.
- The direct HTML edit rule is now hardened: snapshots are baselines only, user-edited HTML must not be replaced by older generated drafts, uncertain reverse-sync cases must keep the HTML change and record partial backend sync, and every changed `./report.html` still needs desktop/mobile visual QA.
- The next practical step is for the user to choose the first `./report.html` section to draft or revise.

#### 11.a Check licenses and links

Status: Started narrowly for first-section sourced figures, patent addendum snapshots, adjacent-AR company snapshots, and Japan patent/project snapshots; MDPI Figure 1 and Nature Communications Figure 1 are recorded in backend license metadata, Apple/Meta/BOE/Samsung/Huawei/Japan patent/project pages and Rokid/XREAL adjacent-AR pages are downloaded as cite-only local snapshots, and report-facing license-clearance prose has been removed from captions and generated references
Outputs: `./figures/licenses.csv`; `./data/metadata/phase8_media_license_register.tsv`; `./data/raw/collection_manifest.tsv`; `./data/raw/source_texts/phase11/S202_apple_us11221488b1_tunable_foveated_lens.html`; `./data/raw/source_texts/phase11/S203_apple_us12306472b1_passive_matrix_lens.html`; `./data/raw/source_texts/phase11/S204_meta_us10248001b1_hmd_lc_lens.html`; `./data/raw/source_texts/phase11/S205_meta_us11880113b2_hybrid_lc_lenses.html`; `./data/raw/source_texts/phase11/S206_boe_us12092919b2_lc_lens_display.html`; `./data/raw/source_texts/phase11/S207_samsung_us8279362b2_lc_lens_panel.html`; `./data/raw/source_texts/phase11/S208_samsung_us20160266447a1_lc_lens_panel.html`; `./data/raw/source_texts/phase11/S209_huawei_us12259598b2_optical_defocus_lens.html`; `./data/raw/source_texts/phase11/S210_rokid_prnewswire_launch.html`; `./data/raw/source_texts/phase11/S211_rokid_ehangzhou_mass_production.html`; `./data/raw/source_texts/phase11/S212_xreal_project_aura_prnewswire.html`; `./data/raw/source_texts/phase11/S213_xreal_us11988839b2.html`; `./data/raw/source_texts/phase11/S214_xreal_androidcentral_viture_lawsuit.html`; `./data/raw/source_texts/phase11/S215_olympus_us4756605a_lc_spectacles.html`; `./data/raw/source_texts/phase11/S216_casio_jp2011118168_lc_lens.html`; `./data/raw/source_texts/phase11/S217_jst_osaka_fresnel_lc_eyeglasses.html`; `./data/raw/source_texts/phase11/S218_osaka_fresnel_lc_lens_jstage.html`; `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`; `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`; `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`; updated `./references.md`; updated `./report.html`
Remaining blockers: Needs full-report external link check and broader backend media/license review before publication

Record restricted assets, broken links, paywalls, and permission requests.

#### 11.b Check accessibility

Status: Started narrowly; visual HTML inspection rule added, Chrome desktop/mobile/fullheight screenshots refreshed after route-strength chart removal, first-section route area checked, mobile overflow fixed again after the main-conclusion edit, first-section responsive tables checked, first-section dimension-toggle/scalable tables checked, first-section highlighted judgment boxes and highlighted main conclusion added, first-section pending-facts placement checked after manufacturing closure moved to Section 2, manufacturing-process chapter checked, Section 2.5 removal checked, Chapter 2 manufacturing-first conclusion checked, Chapter 3 research rewrite and opening polish checked, Chapter 4 chronological company table checked, Chapter 4 Apple/Meta, BOE/Samsung, Huawei, and Japan patent/project rows checked, Table 9 company-mini-investigation layout checked on desktop and mobile, Table 9 `公司/地区` 40% width checked on desktop and mobile, Table 9 field-label alignment checked on desktop and mobile, ANA reference appendix checked, report-facing license-prose cleanup checked, clean reference appendix checked after metadata removal, and first-section figure/table captions added
Outputs: `./data/metadata/rule_backcheck_visual_html_2026-05-23.md`; `./data/metadata/visual_checks/report.html.png`; `./data/metadata/visual_checks/report_chrome_desktop.png`; `./data/metadata/visual_checks/report_chrome_mobile_emulated.png`; `./data/metadata/visual_checks/report_chrome_fullheight.png`; `./data/metadata/visual_checks/report_chrome_mobile_fullheight.png`; `./data/metadata/visual_checks/report_route_area.png`; `./data/metadata/visual_checks/report_analysis_crop_25000.png`; `./data/metadata/visual_checks/report_platform_judgment_desktop_crop.png`; `./data/metadata/visual_checks/report_platform_judgment_mobile_crop.png`; `./data/metadata/visual_checks/report_platform_conclusion_mobile_crop.png`; `./data/metadata/visual_checks/report_main_conclusion_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_main_conclusion_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_application_comparison_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_application_comparison_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_manufacturing_closure_section2_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_manufacturing_closure_section2_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_pending_facts_after_conclusion_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_pending_facts_after_conclusion_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_pending_facts_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_pending_facts_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_manufacturing_process_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_manufacturing_process_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section2_remove_25_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section2_remove_25_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_research_rewrite_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_research_rewrite_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_opening_polish_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_opening_polish_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_experience_conclusion_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section3_experience_conclusion_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_chronological_company_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_chronological_company_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_apple_meta_patents_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_apple_meta_patents_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_apple_meta_patents_mobile_rows_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_apple_meta_patents_desktop_rows_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_desktop_rows_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_mobile_rows_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_desktop_boe_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_mobile_boe_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_huawei_desktop_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_huawei_mobile_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_mini_sections_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_mini_sections_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_region_40_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_company_region_40_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_table9_aligned_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_table9_aligned_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_ana_references_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_ana_references_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_clean_references_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_clean_references_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_license_prose_cleanup_figures_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_license_prose_cleanup_figures_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_license_prose_cleanup_refs_mobile_cdp_crop.png`; `./data/metadata/visual_checks/report_license_prose_cleanup_refs_desktop_cdp_crop.png`
Remaining blockers: Needs semantic accessibility review, full-report mobile readability pass, and caption/table review before publication

Latest Chapter 4 concise-intro visual check:

- `./data/metadata/visual_checks/report_section4_actor_type_intro_concise_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_actor_type_intro_concise_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_country_width_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_country_width_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_intro_past20_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_intro_past20_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_country_width_triple_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_country_width_triple_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_country_width_refined_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_country_width_refined_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_titles_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_titles_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_mini_sections_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_mini_sections_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_region_40_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_region_40_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_table9_aligned_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_table9_aligned_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_japan_company_lines_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_japan_company_lines_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_table_width_consistent_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_table_width_consistent_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_group_analysis_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_company_group_analysis_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section3_table8_caption_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section3_table8_caption_mobile_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_table9_caption_desktop_cdp_crop.png`
- `./data/metadata/visual_checks/report_section4_table9_caption_mobile_cdp_crop.png`

Latest first-chapter dimension-toggle visual check:

- `./data/metadata/visual_checks/report_dimension_toggle_desktop_fullviewport.png`
- `./data/metadata/visual_checks/report_dimension_toggle_mobile_fullviewport.png`

Check semantic headings, alt text, table labels, caption readability, visual layout, and mobile readability.

#### 11.c Finalize release package

Status: Started as release-control scaffold; session-by-session drafting protocol, ledger, Xunwu-style checklist, major-chapter no-default-subsection rule, internal section mapping, mandatory plan-update rule, user-direction track record, style backcheck, Section 2.5 removal, sourced first-section principle figure, web-sourced Figure 2, first-section table numbering, Fresnel/diffractive spatial merge, ANA citation-format rule, ANA material-reading rule, ANA-formatted reference appendix without visible ANA keyword, report-facing license-prose removal rule, report-facing source-metadata suppression rule, highlighted GRIN/Fresnel electric-control eyeglass-priority judgment, highlighted first-chapter main platform-selection judgment, first-chapter application-level comparator judgment, first-section three-dimension column framework with core-question rows, redone route list, inserted manufacturing-process chapter, moved manufacturing closure into Section 2, rewrote Chapter 2 opening and lead-ins to follow Chapter 1 style, strengthened Chapter 2's manufacturing-first main conclusion, retitled and refocused Chapter 3 as `液晶镜片的研究`, polished Chapter 3 opening away from machine-like placement language, sorted Chapter 4 company survey by key public-evidence year, added Apple/Meta/BOE/Samsung/Huawei/Japan patent-company/project lines, flattened later chapters into no-subsection focus-led prose, retired route-strength and metric-coverage charts, removed first-section measurement-rubric interlude, and placed first-section `待核实事实` after the first-chapter conclusion
Outputs: `./data/metadata/phase11_session_drafting_protocol.md`; `./data/metadata/phase11_session_ledger.tsv`; `./data/metadata/phase11_xunwu_style_checklist.md`; `./data/metadata/phase11_internal_section_mapping.md`; `./data/metadata/rule_backcheck_phase11_plan_update_2026-05-23.md`; `./data/metadata/rule_backcheck_ana_citation_format_2026-05-23.md`; `./data/metadata/rule_backcheck_remove_visible_ana_keyword_2026-05-23.md`; `./data/metadata/rule_backcheck_ana_material_reading_2026-05-23.md`; `./data/metadata/rule_backcheck_major_chapter_no_subsections_2026-05-23.md`; `./data/metadata/rule_backcheck_report_license_prose_2026-05-23.md`; `./data/metadata/rule_backcheck_report_reference_metadata_2026-05-23.md`; `./analysis/scripts/check_ana_references.py`; `./data/metadata/phase10_ana_material_reading_queue.tsv`; `./data/metadata/visual_checks/report_section4_huawei_desktop_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_huawei_mobile_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_desktop_rows_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_mobile_rows_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_desktop_boe_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_boe_samsung_mobile_boe_row_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_japan_company_lines_desktop_cdp_crop.png`; `./data/metadata/visual_checks/report_section4_japan_company_lines_mobile_cdp_crop.png`; `./data/raw/source_texts/phase11/S206_boe_us12092919b2_lc_lens_display.html`; `./data/raw/source_texts/phase11/S207_samsung_us8279362b2_lc_lens_panel.html`; `./data/raw/source_texts/phase11/S208_samsung_us20160266447a1_lc_lens_panel.html`; `./data/raw/source_texts/phase11/S209_huawei_us12259598b2_optical_defocus_lens.html`; `./data/raw/source_texts/phase11/S215_olympus_us4756605a_lc_spectacles.html`; `./data/raw/source_texts/phase11/S216_casio_jp2011118168_lc_lens.html`; `./data/raw/source_texts/phase11/S217_jst_osaka_fresnel_lc_eyeglasses.html`; `./data/raw/source_texts/phase11/S218_osaka_fresnel_lc_lens_jstage.html`; `./data/processed/phase5_technology_dimensions.tsv`; `./data/processed/phase5_technology_dimension_matrix.tsv`; `./data/processed/phase5_technology_path_matrix.tsv`; `./data/processed/phase5_application_comparator_matrix.tsv`; `./data/processed/phase5_manufacturing_closure_checklist.tsv`; `./data/processed/phase5_manufacturing_process.tsv`; `./data/processed/phase6_company_survey.tsv`; `./data/processed/phase6_company_institute_timeline.tsv`; `./data/processed/phase9_figure_manifest.tsv`; `./data/metadata/phase9_analysis_notes.md`; `./data/metadata/rule_backcheck_xunwu_style_2026-05-23.md`; `./data/metadata/rule_backcheck_major_chapter_no_subsections_2026-05-23.md`; `./data/metadata/rule_backcheck_phase11_session_drafting_2026-05-23.md`; `./assets/media/figures/mdpi_fast_response_lc_microlens_fig1.png`; `./assets/media/figures/nature_metalens_refractive_diffractive_fig1.png`; `./figures/sourced/mdpi_fast_response_lc_microlens_fig1.png`; `./figures/sourced/nature_metalens_refractive_diffractive_fig1.png`; updated `./analysis/scripts/build_phase9_figures.py`; updated `./analysis/scripts/link_report_citations.py`; updated `./figures/captions.csv`; updated `./figures/licenses.csv`; updated `./data/metadata/phase8_media_license_register.tsv`; updated `./references.md`; updated `./research_log.md`; updated `./report.html`; updated `./agents.md`; updated `./plan.md`
Remaining blockers: Needs user-led section drafting sessions, body-prose style rewrite, official comparator-source expansion, missing ANA metadata/style-spec clarification, final link/license/accessibility/visual review, Apple/Meta/BOE/Samsung/Huawei claim-chart/FTO review, and frozen release package

#### 11.d Reverse-sync user-edited HTML

Status: Started as workflow rule with explicit direct-edit preservation and classification rules; editor session config now points from `report_1.html` to canonical `./report.html`; `./report_2.html` now hides its three-dimension table group and `可查典型路线清单` by default, and its escaped manufacturing-conclusion H2 has been normalized back into a real `decision-highlight` block; `./report_3.html` now has a coherent eight-section editor-draft structure with matched TOC, bridge, visual checks, and all Chapter 5 onward tables captioned; no external user-edited HTML diff has been processed into canonical `./report.html` yet
Outputs: `./agents.md`; `./plan.md`; `./pinegrow.json`; `./_pgbackup/`; `./report_2.html`; `./report_3.html`; `./data/metadata/visual_checks/report_2_dimension_default_hidden_desktop.png`; `./data/metadata/visual_checks/report_2_dimension_default_hidden_mobile.png`; `./data/metadata/visual_checks/report_2_dimension_route_default_hidden_desktop.png`; `./data/metadata/visual_checks/report_2_dimension_route_default_hidden_mobile.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_harmonized_desktop_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_harmonized_mobile_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_block_desktop_cdp.png`; `./data/metadata/visual_checks/report_2_manufacturing_highlight_block_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_top_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_top_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_ch2_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_ch2_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_desktop_final_cdp.png`; `./data/metadata/visual_checks/report_3_harmonized_mobile_final_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch5_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch5_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch6_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_ch6_mobile_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_final_desktop_cdp.png`; `./data/metadata/visual_checks/report_3_table_titles_final_mobile_cdp.png`; `./data/metadata/rule_backcheck_html_reverse_sync_2026-05-24.md`; `./data/metadata/html_edit_snapshots/README.md`; `./data/metadata/phase_status_audit_2026-05-23.md`; `./data/metadata/phase11_session_ledger.tsv`
Remaining blockers: Needs an actual post-WYSIWYG `./report.html` diff or clear user edit window before backend reconciliation can run; `./report_1.html` and `./report_2.html` remain separate non-identical editor files and were not promoted or deleted

This substep exists so the user can edit `./report.html` directly and then ask the agent to make the rest of the repository coherent with that edited file.

The reverse-sync pass must first compare the edited HTML with the best available baseline. Then it classifies each change as prose, layout, heading structure, citation/reference, figure/asset, table/data, or new factual claim. Each category updates a different backend surface: prose and section edits go to `./plan.md` and the Phase 11 ledger; citations go through `./references.md` and citation-index regeneration; source/data claims update `./research_log.md`, `./data/metadata/source_download_queue.tsv`, `./data/raw/collection_manifest.tsv`, and relevant `./data/processed/*.tsv`; figures and assets update `./figures/`, `./assets/`, captions, and backend media registers.

The edited HTML can decide report-facing wording, but it cannot by itself make an unsupported factual claim central. New central claims must either be backed by opened/read sources and citations or marked as `待核实事实` or backend backlog.

Direct-edit rules: preserve user prose, order, and emphasis where possible; never restore an older generated section over user edits without explicit instruction; use `./data/metadata/html_edit_snapshots/` only as diff baselines; treat changed headings, captions, highlighted conclusions, and final judgments as structural changes; treat added or removed citations as reference-work changes; treat new companies, institutes, patents, grants, standards, products, or market claims as source-work changes; and record partial sync in the ledger if a change cannot be confidently classified.

P11-S69 updated Pinegrow's active session file and backup session snapshots so the editor opens `./report.html` rather than `report_1.html`. This was a workflow/config correction only; it did not change the report body. The separate `./report_1.html` file was left in place because it is not identical to `./report.html` and should not be deleted or promoted without an explicit merge/delete decision.

P11-S71 focused only on `./report_2.html`: the `三个维度拆解表` group is now wrapped in a closed native `details` element, so 表一、表二、表三 are hidden by default until the reader clicks `展开三个维度拆解表`. Canonical `./report.html` was not changed in this step.

P11-S72 also focused only on `./report_2.html`: the `可查典型路线清单` paragraph and 表四 are now wrapped in a closed native `details` element, so the route list is hidden by default until the reader clicks `展开可查典型路线清单`. Canonical `./report.html` was not changed in this step.

P11-S73 focused only on `./report_2.html`: an escaped `decision-highlight` HTML string that had been rendered as a false H2 before Chapter 2 was removed, and the real Chapter 2 manufacturing `主要结论` block was normalized to the requested prose. Canonical `./report.html` was not changed in this step.

P11-S74 focused only on `./report_3.html`: its editor-draft TOC was reconciled to the actual eight-section body, a chapter-relationship bridge was added after the TOC, the technical judgment was moved back into Chapter 1, Chapter 2 now starts with its H2 title, and empty sections/figures plus a stray figcaption wrapper were removed. Canonical `./report.html` was not changed in this step.

P11-S75 focused only on `./report_3.html`: all six tables from Chapter 5 onward now have visible captions, numbered 表十二 through 表十七. Canonical `./report.html` was not changed in this step.

Before publication, verify:

- P11-S54 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the concise Chapter 4 opening rewrite.
- P11-S55 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the Chapter 4 country/region column-width fix.
- P11-S56 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the Chapter 4 past-20-years company-intro rewrite.
- P11-S57 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the three-times wider Chapter 4 country/region column.
- P11-S60 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the refined Table 9 country/region column width.
- P11-S61 is recorded in `./data/metadata/phase11_session_ledger.tsv` for Table 9 company-title emphasis and mobile mini-section ordering.
- P11-S62 is recorded in `./data/metadata/phase11_session_ledger.tsv` for Table 9 company mini-investigations using the six requested company lenses.
- P11-S63 is recorded in `./data/metadata/phase11_session_ledger.tsv` for Table 9 `公司/地区` 40% column width.
- P11-S64 is recorded in `./data/metadata/phase11_session_ledger.tsv` for Table 9 field-label alignment.
- P11-S65 is recorded in `./data/metadata/phase11_session_ledger.tsv` for Japan company/project lines in Chapter 4.
- P11-S66 is recorded in `./data/metadata/phase11_session_ledger.tsv` for making Table 9 match the other table widths.
- P11-S67 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the HTML Reverse Sync workflow.
- P11-S68 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the explicit direct HTML edit rules.
- P11-S69 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the Pinegrow session target correction from `report_1.html` to `report.html`.
- P11-S70 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the first-chapter scalable dimension-toggle tables.
- P11-S71 is recorded in `./data/metadata/phase11_session_ledger.tsv` for making `./report_2.html`'s three-dimension table group hidden by default.
- P11-S72 is recorded in `./data/metadata/phase11_session_ledger.tsv` for making `./report_2.html`'s `可查典型路线清单` hidden by default.
- P11-S73 is recorded in `./data/metadata/phase11_session_ledger.tsv` for harmonizing `./report_2.html`'s manufacturing `主要结论` block.
- P11-S74 is recorded in `./data/metadata/phase11_session_ledger.tsv` for harmonizing `./report_3.html`'s chapters, relations, and appearance.
- P11-S75 is recorded in `./data/metadata/phase11_session_ledger.tsv` for filling missing table captions from Chapter 5 onward in `./report_3.html`.
- P11-S58 is recorded in `./data/metadata/phase11_session_ledger.tsv` for the Chapter 4 company-group analysis and Rokid/XREAL adjacent-AR speculation boundary.
- P11-S59 is recorded in `./data/metadata/phase11_session_ledger.tsv` for Chapter 3/4 table captions `表八` through `表十一`.
- Phase outputs are present.
- Central claims have independent support.
- Private material is excluded or approved.
- Figures can be regenerated.
- `./report.html` opens locally and loads assets correctly.

## 3-Day MVP Plan

### Day 1 — Discovery and Architecture

- Keep the workspace clean and create only necessary files.
- Populate `./research_log.md`.
- Add at least 8 vetted sources to `./references.md`.
- Build the `./report.html` skeleton.
- Draft `./data/schema.md`.

### Day 2 — Data and Analysis

- Gather public data, vendor materials, patent materials, and usable media.
- Save raw and processed data.
- Generate at least two reproducible figures.
- Record figure titles, alt text, and license notes.

### Day 3 — HTML Draft and QA

- Assemble the MVP `./report.html`.
- Add citations, figures, and preliminary recommendations.
- Check links, licenses, accessibility, and reproducibility.
- Deliver the report draft and files required for regeneration.

## MVP Acceptance Criteria

- `./report.html` opens locally and contains the main Chinese sections.
- `./references.md` has at least 8 vetted sources.
- `./research_log.md` records queries and top hits.
- At least two figures can be regenerated from `./analysis/`.
- `./data/schema.md` exists.
- All included figures have captions and license notes.
- Known blockers are stated plainly.

## Notes

- Final report language is Chinese.
- Backend docs are mostly English.
- Use numbered citations with URLs and access dates.
- Keep headings separate from substantive content.
- Use H4 headings for phase substeps.
- Phase numbers must remain sequential.
