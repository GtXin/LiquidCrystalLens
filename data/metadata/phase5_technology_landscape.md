# Phase 5 Technology Landscape

## Title

First-pass technology landscape for liquid crystal lenses.

## Contents

Phase 5 has started. This is a report-facing technology pass, not a final technical review. The purpose is to separate liquid crystal lens routes, identify the core tradeoffs, and produce tables that can be used in the Chinese report.

New outputs:

- `data/processed/phase5_glossary.tsv`
- `data/processed/phase5_technology_routes.tsv`
- `data/processed/phase5_measurement_methods.tsv`
- `data/processed/phase5_milestones.tsv`
- updated `report.html` section `一、技术选项和路线分叉`

Sources opened or previewed in this pass:

| Queue id | Status | Use |
|---|---|---|
| S003 | previewed | concentric-electrode review metadata and abstract |
| S019 | previewed | dual-layer electrode route metadata and abstract |
| S026 | opened/read | one-page challenge/application framing |
| S028 | opened/read | LC-embedded metasurface route |
| S030 | opened/read | FlexEnable-affiliated bioplastic LC lens route |
| S037 | blocked | ACS page blocked; not used as evidence |
| S038 | opened/read | holographic projection application route |
| S161 | opened/read | 5 cm aperture AR/VR/HMD LC lens evidence |
| S164 | previewed | AR/VR LC optics review page and abstract |

Main technical judgment:

- Liquid crystal lenses should not be treated as one route. The relevant split is continuous GRIN/refractive lenses, Fresnel/segmented large-aperture lenses, PB/geometric-phase diffractive lenses, fast-response material routes, LC-metasurface routes, flexible film routes, and system-specific application routes.
- The central physical tradeoff is aperture, optical power, and response time. Larger aperture needs larger optical path difference; larger optical path difference often means thicker LC or phase segmentation; thicker LC slows response; segmentation creates diffraction, haze, and MTF penalties.
- For AR/VR, the strongest technical pull is VAC correction, but a usable product requires more than a tunable lens: eye tracking, low system latency, optical quality across gaze angle, low haze, good transmission, low weight, and manufacturable stacking.
- PB/diffractive LC optics are compelling for thin form factor, but the problems move to polarization handling, chromatic aberration, ghost images, efficiency, and stacked element design.
- The strongest open productization evidence in the current pass is the Kent State/Reality Labs 5 cm aperture SID paper, but it is still a conference/sample paper, not proof of shipped product.

What can be drafted now:

- A cautious technology route taxonomy.
- A table of metrics and measurement methods.
- A first-pass milestone line from early LC lenses to 2024 AR/VR routes.
- A warning that company claims must not be confused with measured product readiness.

What is not ready:

- A ranking of winning routes.
- A maturity score by company.
- A China feasibility conclusion.
- A market-size statement.
- Any image/figure reuse from external papers.

Next work:

1. Read full text for S003, S019, S040, and S164.
2. Extract numeric metrics into a comparable dataset: aperture, optical power, response time, voltage, MTF/haze, wavelength, polarization, sample size.
3. Add patent-route mapping from S020, S021, S024, S025, S032, S036, and S166.
4. Compare LC routes against Optotune, Varioptic/Corning, LirOptic, Alvarez, MEMS, and mechanical approaches.
