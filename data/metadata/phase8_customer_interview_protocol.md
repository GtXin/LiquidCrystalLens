# Phase 8 Customer Interview Protocol

## Title

Customer and fieldwork protocol for liquid crystal lens commercialization evidence.

## Contents

This protocol is for future fieldwork only. No private interview material is currently approved for publication. Any quote, private document, or identifiable comment requires explicit consent before it can appear in `./report.html`.

## Target Interview Groups

| Group | Minimum targets | Why it matters | Output |
|---|---:|---|---|
| XR optical module buyers | 3 | Tests whether LC modules solve a current specification problem. | Written sample-evaluation criteria. |
| Machine-vision or industrial imaging integrators | 3 | Tests non-consumer module entry. | Acceptance metrics and pilot budget. |
| Microscope / inspection equipment vendors | 2 | Tests imaging and focus module demand. | Use-case constraints and test protocol. |
| Optical labs / eyewear processors | 3 | Tests PixelOptics-style service and fitting risk. | Lab workflow map and failure modes. |
| Accredited test labs | 3 | Converts standards into sample count, cost, and schedule. | Quote range and test matrix. |
| Patent/regulatory counsel | 2 | Checks FTO and classification blockers. | Memo scope and budget. |

## Core Questions

1. What exact focusing, imaging, or varifocal problem is painful enough to test a new LC module?
2. What metric decides acceptance: aperture, optical power, response, MTF, haze, efficiency, polarization, voltage, thermal behavior, lifetime, or cost?
3. What current solution is used, and what would make switching rational?
4. What sample form is testable: bare cell, packaged module, driver board, optical stack, or full device?
5. What data must the supplier provide before a purchase order?
6. Which standards or internal qualification tests block adoption?
7. What failure mode would end the evaluation immediately?
8. What timeline and budget are realistic for a paid sample or co-development pilot?

## Consent And Publication Rules

- Record `consent_status` before taking notes for publication.
- Store raw notes under `./private/interviews/`, not under public `./data/`.
- Use anonymous summaries only when the interviewee approved anonymous use.
- Do not publish pricing, roadmaps, supplier names, or defect data unless explicitly approved.
- Report-facing output should say `customer interview, anonymized, consented` only after consent exists.

## Data Fields

| Field | Meaning |
|---|---|
| `interview_id` | Stable private ID. |
| `organization_type` | XR buyer, machine vision, optical lab, test lab, counsel, etc. |
| `consent_status` | none, internal_only, anonymous_ok, named_ok. |
| `application` | The use case discussed. |
| `acceptance_metrics` | Metrics required for sample evaluation. |
| `current_solution` | Existing substitute. |
| `qualification_tests` | Tests required before adoption. |
| `pilot_signal` | no interest, unpaid evaluation, paid sample, design-in, purchase order. |
| `publication_limit` | What cannot be disclosed. |

## Report Gate

Customer evidence may influence a central conclusion only if at least two independent organizations provide compatible acceptance criteria or if one organization signs a paid sample/pilot agreement.
