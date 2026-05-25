# Phase 4 Vetting Summary

## Title

Phase 4 first-pass source vetting.

## Contents

Phase 4 has started but is not complete. The current action is a critical first-pass vetting of a representative cross-section from the 200-item source queue, not a full validation of all sources.

Current queue state as of 2026-05-23 after Phase 7/8 update:

| Status | Count |
|---|---:|
| previewed | 5 |
| opened/read | 66 |
| blocked | 6 |
| not read | 123 |
| total | 200 |

Local collection state after the Phase 8 metric-source download pass:

| Status | Count |
|---|---:|
| downloaded or locally snapshotted | 20 |
| not downloaded | 180 |

Newly snapshotted Phase 8 metric sources are S005, S028, S161, S162, S163, and S165. S002 returned 403 and S038 timed out in this pass, so they remain collection backlog items.

New Phase 4 outputs:

- `data/metadata/source_vetting_matrix.tsv`
- `data/metadata/central_claims_review.tsv`
- `data/metadata/phase4_vetting_protocol.md`
- `data/metadata/phase4_next_reading_queue.tsv`
- `references.md` expanded to 200 numbered entries, matching the actionable source queue
- this summary

Current matrix state:

| Vetting bucket | Count |
|---|---:|
| vetted primary | 15 |
| vetted primary, limited use | 22 |
| company claim needing corroboration | 11 |
| secondary source needing corroboration | 16 |
| comparator source | 2 |
| previewed, needs full text | 3 |
| previewed, needs snapshot parse | 1 |
| blocked | 6 |
| method reference | 1 |
| total matrix rows | 77 |

Sources that can be used now, with caution:

| Group | Queue ids | Current use |
|---|---|---|
| Technical primary/review evidence | S002, S005, S026, S038, S161, S162, S163, S165 | Route taxonomy, bottlenecks, XR relevance, historical baseline, productization gates |
| Patent and institute evidence | S006, S007, S008, S014, S022, S023, S039, S166, S170, S176, S186, S187 | R&D organization leads, grant/project leads, patent-origin leads, IP-route mapping, and post-bankruptcy assignment leads |
| Company-origin claims | S009, S010, S011, S012, S029, S030, S031, S033, S168, S177 | Company roster and stated product/manufacturing/IP/channel claims only |
| Comparator source | S015, S034 | Non-LC or adjacent tunable-lens benchmarks for productization comparison |
| Secondary business and industry signals | S013, S151, S154, S157, S158, S159, S169, S171, S174, S178, S180, S181, S182, S183, S184, S185 | Acquisition, funding, demo, trade visibility, failure diagnosis, price/service constraints, and market-entry questions, not central proof |
| Official corporate filing evidence | S167, S173, S179 | Himax/Liqxtal corporate-control history; PixelOptics capital inflow, capital-failure, and bankruptcy corroboration |
| China standards, regulatory, and institute evidence | S191, S192, S193, S194, S195, S196 | China eyewear standards metadata, medical-device classification logic, BUAA profile/project leads, and China feasibility constraints |
| China technology and patent leads | S197, S198, S199, S200 | China prototype metrics and China smart-glasses/LC-spectacle patent/FTO leads |
| Current Greater China company evidence | S188, S189, S190 | Himax current filing context, Liqxtal product claims, and GoerOptics XR supply-chain lead requiring rendered capture |
| PixelOptics manufacturing/channel/failure evidence | S168-S187 | Required negative commercialization case; now split into origin, product architecture, manufacturing, channel, price/service, capital, awards, failure, bankruptcy, asset sale, and IP migration |
| Bankruptcy and failure-history evidence | S171, S172, S173, S178, S180, S187 | PixelOptics negative commercialization case; requires PACER, distributor, service, warranty, Gen2, and official IP-sale follow-up before final root-cause claims |
| Blocked or preview-only candidates | S003, S004, S016, S017, S019, S037, S155, S156, S164 | Do not cite as fully read until opened and vetted |

Critical judgment after this pass:

- Technical sources are strong enough to start the route taxonomy and bottleneck table.
- The Chinese XR invited review is useful for China-facing productization questions, but its maturity claims must be marked as industry perspective.
- UCF, BUAA, CORDIS, Kent, and SPIE/Edinburgh sources now make the research-institute lineage visible enough to draft a cautious R&D organization history.
- Company pages are useful for mapping actors, products, and claims, but they are not enough for conclusions about readiness, customers, manufacturing yield, or revenue.
- Business/news sources are useful leads for acquisition and funding history. S167 is stronger because it is an official filing, but even it proves corporate organization rather than product readiness. S168-S187 now make PixelOptics a mandatory negative eyewear case at case-study depth: origin, launch, partners, manufacturing, price/service, awards, patent/IP, financing, bankruptcy, asset sale, and capital-failure evidence are visible, but exact failure mechanics still need primary records.
- China feasibility is now strong enough for a cautious Phase 7 draft judgment: component/module-first is more defensible than consumer prescription eyewear-first. It is still not investment-grade because CNIPA, official NSFC/CNKI, customer, supplier, and test-lab evidence are incomplete.
- The final report should mark weak evidence directly as `单一公司说法`, `二手报道`, `待核实`, or `不足以判断`.

Blocking issues:

- `S016` was blocked by recaptcha and needs a DOI/publisher alternative.
- `S017` was also blocked by PMC recaptcha.
- `S004` returned challenge validation and needs an accessible PDF/DOI route.
- `S037` was blocked in the current pass.
- The remaining 123 queue items are not read.
- Patent legal status and assignee history need official patent-office checks, not only Google Patents summaries.
- Market-report sources are not yet credible enough for market-size claims.
- No externally sourced images should be published until license status is recorded.
- China standards full texts still need procurement or licensed access; current entries are official metadata pages only.
- GoerOptics source S190 needs rendered-page capture or static official alternative before use beyond supply-chain lead.

Next work needed to close Phase 4:

1. The 50-source opened/read target is met; keep opening/reading queue items for China-specific and patent/legal-status gaps.
2. The 25-source promoted primary/limited/comparator target is met; promote additional sources only after reading and contradiction checks.
3. For every central claim in `data/metadata/central_claims_review.tsv`, require two independent sources or mark the claim as not ready.
4. Continue China-specific vetting before strengthening the China feasibility conclusion beyond `draft_with_caveat`.

Detailed operating rules are now in `data/metadata/phase4_vetting_protocol.md`.

The next 29-source queue is in `data/metadata/phase4_next_reading_queue.tsv`. It is ordered to cover five gaps at the same time:

- technical-route metrics
- patents and control relationships
- company-claim corroboration
- market-entry comparators
- R&D organization history
