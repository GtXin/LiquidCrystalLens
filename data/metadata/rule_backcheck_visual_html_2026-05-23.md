# Visual HTML Rule Backcheck

## Title

Rendered HTML visual-inspection rule added on 2026-05-23.

## Contents

New rule:

- When `./report.html` changes, visually inspect the rendered HTML before final response.
- Use browser or screenshot review at desktop and mobile widths when available.
- Check first viewport, table of contents, headings, body text, tables, figures, captions, citations, references, spacing, wrapping, cropping, and overlap.
- If a proper renderer is unavailable, record the blocker and save the best available visual check note or screenshot under `./data/metadata/visual_checks/`.

Backcheck performed:

- Generated a desktop Quick Look thumbnail for `./report.html`.
- Saved screenshot: `./data/metadata/visual_checks/report.html.png`.
- Inspected the generated image manually.

Backcheck result:

- First viewport is visually acceptable for the desktop thumbnail check.
- Title, subtitle, method paragraph, table of contents, first section heading, bullet list, and first figure block are readable.
- No obvious overlap, broken figure loading, severe cropping, or unreadable text was visible in the checked viewport.

Limitations:

- Quick Look thumbnail is not a full browser QA pass.
- Mobile-width reflow was not checked because the Browser Use Node REPL tool was not exposed and no local Playwright/Chromium renderer was installed in this environment.
- Phase 11 must still perform browser-controlled desktop and mobile visual QA before publication.
