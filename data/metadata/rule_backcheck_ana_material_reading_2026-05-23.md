# Rule Backcheck — ANA Material Reading

Date: 2026-05-23

User direction: ANA citations must be based on reading the material itself and choosing the appropriate visible author, publisher, venue/container, and date fields. They must not be guessed from internal queue labels or source type.

Rule added to `./agents.md`:

- Open and read the source material before improving ANA metadata.
- Use title pages, PDF first pages, patent bibliographic pages, publisher pages, company/institution page metadata, or captured local snapshots.
- Do not infer author, container, publisher, venue, or publication date from filenames, snippets, source type, queue labels, or internal `./references.md` titles.
- Prefer the closest original publication or release surface for metadata; secondary databases, aggregators, blogs, and snippets are leads unless they are the only accessible source and the limitation is recorded.
- Do not mark a citation ANA-complete until the backend queue or note records what was opened/read, which fields were extracted, which fields remain absent, and whether the report-facing output was checked.
- If a visible field is absent, keep it missing in backend metadata instead of guessing.

Immediate backcheck:

- Source [196] was reopened from the live BUAA page.
- The page confirms the project page sits under `Research Field / Research Project`.
- The page footer identifies the publisher/organization as `北航仪器科学与光电工程学院显示与成像研究室`.
- No publication date or personal author is visible on the page, so those fields remain missing.
- `./references.md` entry [196] now records `container` and `publisher` from the material itself.
- `./data/metadata/phase10_ana_material_reading_queue.tsv` records the 71 report-cited references that still need material-level ANA metadata review.

Validators run:

- `python3 analysis/scripts/link_report_citations.py`
- `python3 analysis/scripts/check_ana_references.py`
- `python3 analysis/scripts/check_report_assembly.py`
- `python3 analysis/scripts/check_reference_registry.py`
- `python3 analysis/scripts/check_plan_substep_status.py`
- `python3 analysis/scripts/check_plan_output_paths.py`
- TSV parse and report-facing metadata leak check
