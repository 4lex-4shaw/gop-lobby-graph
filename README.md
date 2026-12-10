# GOP lobby graph

Public map: https://4lex-4shaw.github.io/gop-lobby-graph/

That address serves the map after two steps. Merge the site workflow onto `main`. Then, in the repository settings, open Pages, Build and deployment, and set Source to GitHub Actions. The workflow `.github/workflows/pages.yml` publishes the site. Until those steps are done, GitHub returns a 404 for that address.

The page is the v14 influence map (`full/map/v14/page_v11.canvas.tsx`). It draws lobbyists, members of Congress, clients, committees, and the money, lobbying, foreign-agent, outside-spending, and social ties already packed in that file. Search, filters, the time window, and the rankings below the map all read those records. The map opens on October 2024 through December 2026. Choose All time in the time window to include the earlier years.

## Site

GitHub Actions (`.github/workflows/pages.yml`) builds `site/` and deploys `site/dist` to GitHub Pages on each push to `main`. The site is one HTML page, one stylesheet, and one JavaScript bundle. The bundle is the map page, with its packed records, plus a small browser renderer for the page layout. Nothing is fetched from a database or an API at view time.

The raw files under `full/` are about 1.2 GB, which is over the GitHub Pages site limit, and several of them are over the 100 MB file limit. Those files stay in the repository and are not part of the Pages upload. The map page already chooses which entities are drawn and which stay searchable only. That selection is described on the page under Drawn vs indexed. The public page adds no rows of its own.

Build locally from the repository root:

```
cd site
npm ci
npm run build
```

Open `site/dist/index.html` through a local web server. The page script is loaded from the same directory.

Pages has to be turned on once, in the repository settings: Settings, Pages, Build and deployment, Source, GitHub Actions. After that, the workflow above publishes the site.

## Pilot files (November 2026 feasibility sample)

- PILOT_REPORT.md: findings, coverage, budget and full-build plan
- pilot_network.png: network plus a chart of X visibility vs LD-203 money ties
- pilot_lobbyist_ranking.csv: 15 lobbyists with social metrics, PageRank, LDA sample counts and LD-203 matches
- pilot_edges_posts.csv: one row per (post, member, lobbyist), with URL, date, type, era, snippet and needs_review
- pilot_edges_weighted.csv: aggregated member-lobbyist pairs (lobbying era)
- pilot_ld203_contributions.csv, ld203_summary.json: LD-203 FECA items with GOP-member name matches
- lda_firm_income_2025.csv: firm LD-2 income for firms fully fetched so far
- nodes_gop_members.csv, pilot_lobbyists.json: node lists, handles and confidence levels
- pilot_queries.json, x_call_log.csv, x_posts_raw.jsonl: exact queries, call log and raw posts (append-only)
- lda/: LDA raw pulls (append-only jsonl)
- bluesky/: Bluesky actor-search feasibility sample
- Scripts: ingest.py, build_graph.py (classifier rules_v2), rank_and_plot.py, ld203_match.py

No images of people are stored. People are identified only from captions, @tags and alt text.

## Full dataset

`full/` holds the later pulls (LDA, FEC, FARA, ethics, legislative, executive, outside money, X, Instagram) and `full/map/` holds the influence map, through v14. The public page is that v14 map.
