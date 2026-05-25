# Phase 4 Vetting Protocol

## Title

Detailed source-vetting protocol for the liquid crystal lens report.

## Contents

This protocol defines how Phase 4 turns the current 200-source queue into report-ready evidence. It is stricter than a normal bibliography pass because the final report must distinguish facts, company claims, secondary reports, and judgments.

## Operating Principle

Every source must answer four questions before it can influence the report:

- What exact claim does this source support?
- Is the source primary, secondary, promotional, or only a lead?
- What independent source would challenge or corroborate it?
- Can text, figures, tables, or data from it be reused legally?

No source should be promoted only because it looks relevant from title, abstract, snippet, or search result.

## Evidence Classes

| Class | Meaning | Examples | Report use |
|---|---|---|---|
| A | Primary or peer-reviewed source with clear metadata and direct relevance | Peer-reviewed paper, patent office record, official grant page, official lab repository | Can support factual statements if read and cited |
| A- | Strong source but limited by scope, age, or missing legal/status check | Review article, patent aggregator with legal-status warning, official archive | Can support draft claims with caveat |
| B+ | Credible source but needs corroboration for central claims | Institute profile, invited review, conference record, technology-transfer page | Good for leads, timelines, and bounded facts |
| B | Company or vendor primary source | Company product page, press release, patent list | Use as "company says"; not proof of adoption or readiness |
| B- | Analyst/trade source with domain knowledge | KGOnTech, Display Daily, trade press | Good for questions and triangulation, not final proof |
| C+ | General news, VC, M&A, or market database | TechCrunch, Crunchbase, acquisition databases | Business signal only unless independently confirmed |
| C | Weak, inaccessible, unclear, or only search-result level | Blocked pages, snippets, undownloaded PDFs | Do not cite as read |

## Vetting Status Rules

| status | Meaning | Promotion rule |
|---|---|---|
| vetted_primary | Source can support direct factual claims in the report | Use with citation; still note scope limits |
| vetted_primary_limited | Source is real and useful but limited by age, affiliation, missing data, or narrow scope | Use for bounded facts and leads only |
| vetted_comparator | Non-LC or adjacent source useful for benchmark comparison | Use only in comparator/productization tables |
| company_claim_needs_corroboration | Source is from the company or vendor being described | Phrase as company claim until independently verified |
| secondary_needs_corroboration | News, analyst, or trade source | Use as lead or business signal; corroborate before central claim |
| method_reference | Source informs report method, not LC lens facts | Keep out of evidence counts for LC claims |
| blocked | Source could not be read | Do not cite as read; find alternative access |

## Claim Promotion Test

A central claim can move into `report.html` only when all checks pass:

| Check | Requirement |
|---|---|
| Source count | At least two independent sources |
| Independence | Not two versions of the same press release, same company page, or same paper summary |
| Source mix | Prefer one primary/peer-reviewed source plus one patent, grant, company filing, standard, or independent trade source |
| Scope match | Source must support the exact claim, not a broader adjacent statement |
| Date match | Source must be current enough for commercial, company, market, or regulatory claims |
| Contradiction check | Conflicting evidence must be recorded, not ignored |
| License check | Figures, photos, and tables need explicit reuse status before publication |

If these checks do not pass, the report should use one of these labels:

- `单一来源`
- `公司说法`
- `二手报道`
- `待核实`
- `不足以判断`

## Section-Level Minimum Evidence

| Report section | Minimum before serious drafting | Current gap |
|---|---|---|
| 一、技术选项和路线分叉 | 10 technical sources with metrics covering refractive, diffractive/PB, blue-phase/polymer, modal, large-aperture, and metasurface routes | Need more numeric extraction from papers |
| 二、研究机构、课题和资助 | 8 institute/grant/lab records across UCF, Kent, BUAA, Europe, China, and corporate-sponsored projects | China grant verification weak |
| 三、公司调查 | 12 company/company-adjacent records with clear distinction between product claim, patent claim, shipment/customer evidence, and funding | Customer/revenue evidence mostly absent |
| 四、公司与机构的研发组织史 | 8 records tying inventors, assignees, licenses, grants, acquisitions, and research groups | Patent-family and corporate-history verification incomplete |
| 五、产品化关口和市场入口 | 10 sources covering apertures, response time, haze, efficiency, voltage, reliability, substitutes, and qualification | Comparator set incomplete |
| 六、中国路径 | 12 China-specific records from CNKI, CNIPA, NSFC, companies, suppliers, standards, and local news | Not ready |
| 七、证据缺口和下一轮调查 | All blocked/paywalled/uncertain sources tagged with next action | Ongoing |
| 结论：什么样的公司会成功 | Must draw only from sections above; no standalone unsupported conclusion | Not ready |

## Source-Type Handling

| Source type | What to extract | What not to conclude from it alone |
|---|---|---|
| Paper/review | Metrics, route taxonomy, experiment conditions, cited prior art, limitations | Commercial readiness |
| Patent | Inventor, assignee, priority, claims, family, jurisdictions, control relationships | Product existence, freedom to operate, market value |
| Grant/project page | Sponsor, dates, institution, technical objective, collaborators | Success or product outcome |
| Company page | Product names, claims, target markets, stated manufacturing model | Customers, yield, revenue, reliability |
| Press release | Launch timing, named partners, events, claimed demonstrations | Independent validation |
| Trade/analyst/news | Market signal, acquisition/funding leads, third-party skepticism | Technical proof |
| Market report | Claimed market size, segmentation, methodology if visible | Central market-size claim without method transparency |
| China source | Institute/company/patent/supply-chain/regulatory facts | China feasibility without independent corroboration |

## Blocking Rules

- For recaptcha or challenge-validation pages, find DOI, publisher page, arXiv, institutional repository, or patent-office mirror.
- For paywalled papers, record metadata and use abstract only as a lead unless another legal source is available.
- For company pages with no date, record access date and check archived pages before making timeline claims.
- For images, charts, and tables, assume no reuse until license metadata is recorded.

## Close Criteria

Phase 4 can close only when:

- At least 50 queue sources are opened/read.
- At least 25 sources are promoted as `vetted_primary`, `vetted_primary_limited`, or `vetted_comparator`.
- Every central claim in `data/metadata/central_claims_review.tsv` has either two independent supporting sources or `not_ready_for_central_claim`.
- Company-readiness claims are separated into product claim, patent claim, demonstration claim, customer evidence, shipment evidence, and revenue evidence.
- China feasibility has a separate CNKI/NSFC/CNIPA/company-registry pass.
- `references.md` is updated with all promoted report sources.
- Reusable media has license records or is excluded.
