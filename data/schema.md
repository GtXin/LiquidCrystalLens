# Data Schema

## Purpose

Define fields, units, provenance, and quality checks for datasets used in the liquid crystal lens report.

The schema is designed for evidence-led reporting. Every processed row should trace to a raw source, a source ID, a method, and a limitation note. Do not promote a claim into `report.html` unless the row identifies its source and evidence strength.

## Dataset Families

| Dataset | Location | Purpose |
|---|---|---|
| `source_registry` | `./data/metadata/source_download_queue.tsv`, `./references.md` | All candidate, downloaded, opened, blocked, and cited sources. |
| `source_vetting` | `./data/metadata/source_vetting_matrix.tsv` | Credibility, limitations, evidence contribution, and next action for vetted sources. |
| `central_claims` | `./data/metadata/central_claims_review.tsv` | Claim-level readiness and two-source support. |
| `technical_metrics` | `./data/processed/phase8_metric_extraction_template.tsv` | Numeric values extracted from papers, patents, datasheets, and measurements. |
| `company_evidence` | `./data/processed/phase6_company_survey.tsv` | Company claims, independent corroboration, productization evidence, and gaps. |
| `institute_grants` | `./data/processed/phase6_institute_roster.tsv` | Institutes, grants, sponsors, researchers, and output links. |
| `rd_models` | `./data/processed/phase6_rd_models.tsv`, `./data/processed/phase6_company_institute_timeline.tsv` | Company-institute organization models and historical sequence. |
| `china_feasibility` | `./data/processed/phase7_china_feasibility_matrix.tsv` | China feasibility judgments, source support, go/no-go thresholds, and next verification. |
| `resource_plan` | `./data/processed/phase7_resource_plan.tsv` | People, equipment, timeline, output metrics, and stop conditions. |
| `risk_checklist` | `./data/processed/phase7_risk_checklist.tsv` | Technical, commercial, regulatory, IP, supply-chain, and fundraising risks. |
| `media_assets` | `./data/metadata/phase8_media_license_register.tsv`, `./figures/licenses.csv` | Figure/image source, caption, license, and publication clearance. |
| `raw_manifest` | `./data/raw/collection_manifest.tsv` | Raw snapshots, downloads, file hashes, access dates, and license notes. |
| `quantitative_claims` | `./data/processed/phase8_quantitative_claims.tsv` | Non-technical numeric facts such as financing, ownership, units reported, standards dates, and source-count metrics. |
| `standards_regulatory` | `./data/processed/phase8_standards_regulatory_matrix.tsv` | Eyewear, electronics, battery, EMC, ingress, software, and medical-claim test/regulatory gaps. |
| `evidence_gap_priority` | `./data/processed/phase8_evidence_gap_priority.tsv` | Prioritized next-source and fieldwork gaps that can change report conclusions. |
| `phase9_figures` | `./data/processed/phase9_figure_manifest.tsv`, `./figures/captions.csv`, `./figures/licenses.csv` | Generated chart inventory, captions, alt text, source data, and license status. |
| `phase10_citations` | `./data/processed/phase10_citation_index.tsv` | Numbered references used in `./report.html` and their link target. |
| `phase10_assembly_checks` | `./data/processed/phase10_asset_manifest.tsv`, `./data/processed/phase10_link_check.tsv` | Report image assets, alt-text presence, internal links, and unresolved external/file links. |
| `phase11_session_drafting` | `./data/metadata/phase11_session_ledger.tsv`, `./data/metadata/phase11_session_drafting_protocol.md`, `./data/metadata/phase11_xunwu_style_checklist.md`, `./data/metadata/phase11_internal_section_mapping.md` | Session-by-session report drafting targets, evidence inputs, outputs, internal section-to-phase mapping, Xunwu-style checks, validation state, visual-check state, blockers, and next actions. |

## Global Fields

Use these fields for new processed datasets unless a narrower schema is justified.

| Field | Type | Required | Description |
|---|---|---|---|
| `record_id` | string | yes | Stable row ID, unique within the dataset. |
| `dataset` | string | yes | Dataset family name. |
| `title` | string | yes | Human-readable title. Titles must not contain the full contents. |
| `contents` | string | yes | Summary, description, or extracted fact. |
| `source_ids` | string | yes | Semicolon-separated queue IDs such as `S197; S198`. |
| `reference_numbers` | string | when cited | Semicolon-separated report reference numbers such as `[197]; [198]`. |
| `source_urls` | string | when external | Semicolon-separated source URLs. |
| `raw_location` | path | when downloaded | Path under `./data/raw/` or `./data/raw/source_texts/`. |
| `processed_location` | path | when processed | Path under `./data/processed/` or `./figures/`. |
| `access_date` | date | yes | Date the source was accessed, ISO format. |
| `evidence_type` | enum | yes | `paper`, `patent`, `standard`, `filing`, `company_claim`, `news`, `dataset`, `measurement`, `interview`, `local_analysis`. |
| `credibility_tier` | enum | yes | `A`, `A-`, `B+`, `B`, `B-`, `C+`, `C`, or `blocked`. |
| `read_status` | enum | yes | `opened_read`, `previewed`, `not_read`, `blocked`, `local_only`. |
| `claim_scope` | string | yes | What this row can and cannot support. |
| `limitations` | string | yes | Weaknesses, missing corroboration, or context limits. |
| `license_note` | string | yes | Reuse permission and publication restriction. |
| `review_status` | enum | yes | `draft`, `checked`, `needs_corroboration`, `blocked`, `ready_for_report`. |

## Technical Metrics Fields

Use `./data/processed/phase8_metric_extraction_template.tsv` for literature and measurement extraction.

The current first-pass extracted dataset is `./data/processed/phase8_metric_extraction.tsv`. The template remains as a starter shape; the extracted dataset should be treated as the current analysis input.

| Field | Type | Unit/Format | Description |
|---|---|---|---|
| `metric_id` | string | string | Stable metric ID. |
| `source_ids` | string | IDs | Source IDs that support the value. |
| `device_or_route` | string | text | Refractive LC lens, Fresnel LC lens, PB/geometric phase lens, modal LC lens, blue-phase lens, etc. |
| `application_context` | string | text | Eyewear, XR, HMD, imaging, microscope, industrial, comparator. |
| `metric_name` | string | controlled text | `aperture`, `optical_power`, `focal_length`, `response_time`, `voltage`, `frequency`, `haze`, `transmittance`, `efficiency`, `MTF`, `wavefront_error`, `temperature`, `lifetime`, `sample_size`, etc. |
| `value` | number/string | numeric preferred | Extracted value or range. |
| `unit` | string | SI or optical unit | Examples: `mm`, `cm`, `D`, `ms`, `s`, `V`, `Hz`, `%`, `nm`, `degC`. |
| `value_min` | number | optional | Lower bound if range. |
| `value_max` | number | optional | Upper bound if range. |
| `uncertainty` | string | optional | Reported uncertainty, error bar, or extraction uncertainty. |
| `sample_size` | string | optional | Device/sample count, if available. |
| `wavelength_nm` | number/string | nm | Measurement wavelength. |
| `temperature_c` | number/string | degC | Measurement temperature. |
| `polarization_state` | string | text | Input/output polarization condition. |
| `instrument` | string | text | Instrument or setup. |
| `method` | string | text | Measurement method, equation, or extraction method. |
| `extraction_quote` | string | short text | Short exact excerpt only when necessary; keep copyright limits. |
| `figure_table_reference` | string | text | Source figure, table, equation, page, or paragraph. |
| `quality_flag` | enum | `ok`, `estimated`, `abstract_only`, `needs_fulltext`, `blocked`, `contradiction` | Extraction quality. |
| `notes` | string | text | Extra context. |

## Company And Institute Fields

| Field | Type | Description |
|---|---|---|
| `actor_id` | string | Stable company or institute ID. |
| `actor_name` | string | Company, lab, university, or research group. |
| `region` | string | Country/region and city if known. |
| `role` | string | `startup`, `corporate`, `institute`, `supplier`, `customer`, `investor`, `test_lab`, `regulator`. |
| `technology_route` | string | LC route or adjacent route. |
| `product_or_project` | string | Product, demo, grant, or project. |
| `evidence_label` | enum | `primary`, `company_claim`, `secondary`, `patent`, `filing`, `blocked`, `needs_corroboration`. |
| `commercial_signal` | string | Customer, shipment, funding, acquisition, launch, award, failure, or none. |
| `report_use` | string | Report section where the row can be used. |
| `next_verification` | string | Next source, interview, database, or document needed. |

## China Feasibility Fields

| Field | Type | Description |
|---|---|---|
| `track` | string | Feasibility topic or route. |
| `china_condition` | string | China-specific fact, opportunity, or constraint. |
| `current_evidence` | string | Evidence summary. |
| `evidence_sources` | string | Source IDs. |
| `evidence_strength` | enum | `strong`, `medium`, `weak`, `strong_for_caution`, `gap`. |
| `founder_implication` | string | What this means for a China company. |
| `go_no_go_threshold` | string | Testable condition for proceeding. |
| `what_to_verify_next` | string | Specific next research action. |

## Figure Manifest Fields

Use `./data/processed/phase9_figure_manifest.tsv` for generated report graphics.

| Field | Type | Description |
|---|---|---|
| `figure_id` | string | Stable ID such as `F9-01`. |
| `title` | string | Report-facing Chinese figure title. |
| `contents` | string | Short machine-readable description. |
| `file_path` | path | Generated source figure under `./figures/generated/`. |
| `asset_path` | path | Report-facing copied asset under `./assets/media/figures/`. |
| `data_sources` | string | Input TSV/CSV files used to generate the figure. |
| `caption` | string | Chinese report caption. |
| `alt_text` | string | Accessibility text. |
| `license_note` | string | Publication license status. |
| `method_note` | string | Reproducibility method. |

## Raw Data Rules

- Do not modify files under `./data/raw/`.
- Every raw file should appear in `./data/raw/collection_manifest.tsv`.
- If a file is a snapshot of a webpage, record the URL, access date, download date, and source ID.
- If a file is paywalled, blocked, or only previewed, record that state instead of silently omitting it.
- Do not place private interview notes in the public report without consent.

## Processed Data Rules

- Each processed row must trace to `source_ids` or a local measurement `sample_id`.
- Each numeric value should include unit, method, and uncertainty where possible.
- Use explicit `title` and `contents` fields when the dataset contains descriptive text.
- Mark `company_claim`, `single_source`, `secondary`, `inference`, or `not_enough_evidence` directly in the row when relevant.
- Do not merge contradictory values into one row; create separate rows and mark `quality_flag=contradiction`.

## Validation Rules

- TSV files must parse with Python `csv.DictReader(..., delimiter="\t")`.
- `source_ids` must exist in `./data/metadata/source_download_queue.tsv`.
- Report citations should point to `./references.md` numbered entries.
- Central claims in `./data/metadata/central_claims_review.tsv` need at least two independent sources or must be marked `not_ready_for_central_claim`.
- External media must not be published unless `license_clearance=cleared` in `./data/metadata/phase8_media_license_register.tsv` or `./figures/licenses.csv`.
