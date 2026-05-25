# HTML Edit Snapshots

Use this folder for optional baselines before direct user edits to `./report.html`.

Suggested filename format:

```text
report_before_user_edit_YYYY-MM-DD_HHMM.html
```

After the user finishes direct editing, compare the current `./report.html` against the closest baseline snapshot, classify the changes, and run the HTML Reverse Sync workflow.

## Rules

- The edited `./report.html` is the report-facing input. Do not overwrite it with an older generated draft.
- Keep user edits unless they create invalid HTML, broken citations, unsupported central claims, missing assets, or visible layout problems.
- Use snapshots only as diff baselines, not as restoration targets unless the user explicitly asks for restoration.
- Classify changes before syncing: prose, layout, headings, citations, tables, data claims, figures, assets, or new factual claims.
- Sync each category to its backend owner: `./plan.md`, `./data/metadata/phase11_session_ledger.tsv`, `./references.md`, `./research_log.md`, source queues, raw manifests, processed TSVs, figures, assets, and visual-check notes as applicable.
- New factual claims must be opened, read, and cited before they become central conclusions. Otherwise record them as `待核实事实` or backend backlog.
- If no baseline snapshot exists, use git diff, timestamps, rendered text comparison, and the user's section notes. Record the uncertainty in the Phase 11 ledger.
- Any changed `./report.html` must pass HTML parse, citation checks, relevant data/file validators, and desktop/mobile visual inspection before final response.
