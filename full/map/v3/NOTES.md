# v3: multi-select spheres, indexed ties, unified palette (2026-12-01 ET)

Same Page (canvas 10572e4a-64c3-4ddd-9e73-ec0c5658be57). `page_v3.canvas.tsx` is the published source and is authoritative.

- `s5x_graph.py`: copy of v2 `s5_graph.py` that treats every lobbyist, member and client in the index as drawable, so ties
  of indexed-only entities are built too. Writes `/workspace/mapbuild/v3/s5x.pkl` (not committed, ~5 s to rebuild; v2 pickles untouched).
- `s7_indexed_ties.py`: keeps s5x edges whose endpoints are both Page rows, at least one indexed-only, and not already in v2;
  caps at 6 per (indexed entity, tie type) by confidence then value; places each indexed entity at the mean of its drawn
  neighbours plus an 18-unit golden-angle offset. Output `map_v3_indexed.json`: `ixp` (`idx.x.y` base 36) and `ixe` (same edge
  format as v2 `es`). 271 of 350 indexed entities placed, 1,031 edges (952 high, 55 medium, 24 low); 79 indexed entities have no ties.
- `build_v3.py` + `parts/`: how the v3 code was assembled from the v2 source (base = v2 `page_v2.canvas.tsx` with the
  4lex-4shaw sources URL). One later edit (the "Include medium and low ties" button) was applied directly.
- `test/`: `harness.py "<query>" [conf]` recomputes the combined-sphere counts in Python; `run.tsx` + `grok_canvas_mock.js`
  server-render the Page with bun and react-dom (mock kit) as a smoke test.

## Multi-select
Search results are toggles (plus "Select all", "Show selection on map", "Close results"); shift / Ctrl / ⌘ + click on the map
or on a table name adds or removes; a plain click still selects one. Chips with × remove, "Highlight ties of" (all, shared only,
one selection), "Fit selection", "Clear selection". Combined ties respect layer, type, confidence, min-$ and party filters
(the single-entity panel stays unfiltered, as in v2). Selections are drawn with an ink ring and number; neighbours are labelled
with the numbers of the selections they tie to; shared neighbours get a dashed ring and ◆1+2. Combined money counts each tie once.

## Unified palette (nodes and ties share one colour per family; party colours only fill people)
Party (lobbyist circles, member squares): R #D62728, D #1F77B4, I #9467BD, Mixed #7F7F7F, Unknown #A3A3A3.
Money #2CA02C (PACs/party committees, bundlers) · Lobbying #FF7F0E (clients) · Revolving door #E377C2 (ties only) ·
Foreign #17BECF (foreign principals, FARA registrants) · Outside & dark money #BCBD22 (super PACs/IE spenders, nonprofits/527s) ·
Legislative #6B6ECF (committees diamond, bills inverted triangle, caucuses hexagon) · Executive #E7BA52 (agencies) ·
Ethics & travel #8C564B (travel sponsors) · Social #A55194 (ties only).

## Tests (2026-12-01)
- "qatar" → Embassy of the State of Qatar (801) + Qatar Foundation (817): 0 ties at high confidence (all 4 are medium
  "foreign principal → registrant"); at + Medium / + Low: 4 ties, 4 neighbours (Mercury, Cornerstone, BGR; Venable), 0 shared, $0.
- "national association" (9 matches): 47 ties, 31 neighbours, 5 shared (White House and EOP, EPA, Shawn Donilon, Treasury, HHS),
  2 ties between selections, combined $79,606,477 (each tie once); 6 more hidden at high confidence.
- Page data re-verified: 1,294 rows and 3,316 edges vs map_v2.json, IXP/IXE vs map_v3_indexed.json, 0 mismatches.
