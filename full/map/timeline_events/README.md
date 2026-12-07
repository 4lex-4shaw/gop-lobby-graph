# Policy timeline (map v13) — data and UI

Built 2026-12-07 (ET) for the "DC influence map" Page. Adds a **Show policy timeline** button that lines up each mapped entity's dated payments with high-relevance policy events (bills that became law / were vetoed / passed a chamber in the 119th, presidential documents and other executive actions, Trump posts). Nothing renders until the button is clicked. Timeline, not causation.

## Pipeline
`./build_v13.sh <graph_out> <src_page> <workdir> <dst_page> <minlines> <broadN> <broadMin> <TL_L> <TL_E> <TL_P> <profmin>`

Final v13 build: `./build_v13.sh ../v12/out ../v12/page_v9.canvas.tsx ../v13/work ../v13/page_v10.canvas.tsx 4 300 8 100 120 150 0`

Steps: make_ids.py → build_events.py → money_nodes.py → pack.py → make_method.py → repack_blobs.py (zopfli, needs zvenv: `python3 -m venv zvenv && zvenv/bin/pip install zopfli`) → patch_timeline.py.

- Sources (raw/, append-only, timestamped): Federal Register presidential documents meta + full text (pull_fr.py, pull_fr_text.py), GovInfo BILLSTATUS bulk zips 111th–119th (pull_billstatus.py; zips kept on box only, ~368 MB), Trump X archive CSVs (gz copies committed), Truth Social (crawl_truth_topup.py), LD-2 bill citations (parse_ld2_links.py → evidence/).
- post_dir.csv: hand review of every candidate Trump post (+ / − / 0 / x = dropped). Unreviewed candidates are written to `<workdir>/posts_unreviewed.tsv`.
- curated_dir.py: hand-assessed direction for named / curated (MRB-11) executive actions. rules.py: industry rules.
- repack_blobs.py re-compresses the page's existing gzip blobs with zopfli (same bytes after gunzip; −152 KB on v12) to make room under the 2 MB cap.
- ui/: code spliced into the page by patch_timeline.py. browser_test/: headless Chromium checks under a no-eval CSP (test_tl.py, test_v12.py regression).
