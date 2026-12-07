Headless check of the Page under a CSP with no 'unsafe-eval' (2026-12-07 ET).
Setup: copy shim/ to node_modules/grok/, add react and react-dom 18, copy the page to page.tsx, then
`bun build entry.tsx --outfile bundle.js --target browser` and `python3 test.py "Ballard Partners" "Susie Wiles" "Tony Fabrizio"`
(Playwright + Chromium). test.py reports console errors, CSP violations, render counts, the 2009 window and the shared-strip vs label tags.
The shim stands in for grok/canvas UI components with plain HTML; it is not the production canvas renderer.
