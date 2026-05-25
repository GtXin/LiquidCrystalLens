# Phase 9 Analysis Notes

## Title

First-pass reproducible figure generation.

## Contents

Phase 9 now has a standard-library Python script:

- `./analysis/scripts/build_phase9_figures.py`

The script reads existing processed TSVs and generates five report-facing SVG charts:

1. `./figures/generated/phase9_source_funnel.svg`
2. `./figures/generated/phase9_rd_timeline.svg`
3. `./figures/generated/phase9_risk_heatmap.svg`
4. `./figures/generated/phase9_china_path_matrix.svg`
5. `./figures/generated/phase9_ideal_company_loop.svg`

The former route-strength figure was retired on 2026-05-23 because the report now treats route judgment through the first-section three-dimension matrix and the later manufacturing-closure gate, not through a standalone route-strength chart.

The former metric-coverage figure was retired from `./report.html` on 2026-05-23 because the first chapter now ends on the user's highlighted platform-selection conclusion rather than a measurement-method interlude.

The script also copies report-facing assets to `./assets/media/figures/` and regenerates:

- `./figures/captions.csv`
- `./figures/licenses.csv`
- `./data/processed/phase9_figure_manifest.tsv`
- `./data/processed/phase9_source_readiness_summary.tsv`

Current source/data summary from generated output:

| Metric | Value |
|---|---:|
| queue rows | 201 |
| opened/read | 67 |
| previewed | 5 |
| blocked | 6 |
| not read | 123 |
| downloaded/local snapshots | 21 |
| vetting rows | 78 |
| promoted primary/limited/comparator | 40 |
| Phase 8 metric rows | 22 |
| generated figures | 5 |

## Limits

The figures are report-structure and evidence-readiness figures. They do not prove market size, product cost, manufacturing yield, customer adoption, patent freedom-to-operate, or regulatory clearance.
