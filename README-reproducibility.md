# Reproducibility

## Status

Phase 9 first-pass figures have been generated from local TSV files. They are SVG files produced without external plotting libraries.

## Expected Workflow

Regenerate all Phase 9 figures and their metadata with:

```bash
python3 analysis/scripts/build_phase9_figures.py
```

Link report citations and refresh the report citation index with:

```bash
python3 analysis/scripts/link_report_citations.py
```

Check report assets, alt-text presence, and internal anchors with:

```bash
python3 analysis/scripts/check_report_assembly.py
```

## Inputs

- `./data/metadata/source_download_queue.tsv`
- `./data/metadata/source_vetting_matrix.tsv`
- `./data/processed/phase5_technology_routes.tsv`
- `./data/processed/phase5_milestones.tsv`
- `./data/processed/phase6_company_institute_timeline.tsv`
- `./data/processed/phase7_china_feasibility_matrix.tsv`
- `./data/processed/phase7_resource_plan.tsv`
- `./data/processed/phase7_risk_checklist.tsv`
- `./data/processed/phase8_metric_extraction.tsv`

## Outputs

- `./figures/generated/*.svg`
- `./assets/media/figures/*.svg`
- `./figures/captions.csv`
- `./figures/licenses.csv`
- `./data/processed/phase9_figure_manifest.tsv`
- `./data/processed/phase9_source_readiness_summary.tsv`
- `./data/processed/phase10_citation_index.tsv`
- `./data/processed/phase10_asset_manifest.tsv`
- `./data/processed/phase10_link_check.tsv`

## Notes

The figures are generated from local processed data and do not reuse external images. External paper, patent, or company figures remain blocked unless license clearance is recorded.
