Headless check of the Page under a CSP with no 'unsafe-eval' (2026-12-07 ET).
Setup: copy shim/ to node_modules/grok/, add react and react-dom 18, copy the page to page.tsx, then
`bun build entry.tsx --outfile bundle.js --target browser` and `python3 test.py "Ballard Partners" "Susie Wiles" "Tony Fabrizio"`
(Playwright + Chromium). test.py reports console errors, CSP violations, render counts, the 2009 window and the shared-strip vs label tags.
The shim stands in for grok/canvas UI components with plain HTML; it is not the production canvas renderer.

v11 (2026-12-07 ET): `python3 test_v11.py` checks the defaults (window 2024-10..latest, Group by firm), the details (Party lean and Lean evidence) for Covington, RGA, DGA, CLF, Caitlin Koury and Lucas / Compton, multi-select (Ballard + Wiles + Fabrizio), people mode and all-time. Its counts are [circles, lines, lines anchored at unplaced (0,0) nodes]; the third must be 0. It writes shot_v11.png. The shim's Properties now renders "label: value".
