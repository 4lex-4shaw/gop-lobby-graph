# Map v14: page_v11.canvas.tsx (2026-12-08 ET)

This is v13 (a762c08, page_v10) plus **Trump crypto ventures**: World Liberty Financial (WLFI and USD1), the $TRUMP memecoin and the $MELANIA memecoin. It also adds who invested in them, partnered with them or held them, and links them to the policy timeline. Requested by Alex on 2026-12-08: "include investments into trump crypto ventures: the TRUMP memecoin, the MELANIA memecoin, and the WLFI venture".

Size is 1,985,856 bytes (v13 was 1,949,338). The cap is 2 MB, and the target was under 2,000,000. Nothing existing was dropped.

## What was added
- **8 vehicles (kind T, lean R by control):**
  - WLF Holdco / World Liberty Financial, Inc.
  - DT Marks DEFI LLC
  - USD1 / Stablecoin Holdco
  - DT Marks SC LLC
  - $TRUMP
  - CIC Digital LLC
  - $MELANIA
  - MKT World LLC
- **61 new nodes of kind Y** ("Investor, partner or insider in a Trump crypto venture"). These include:
  - 19 unattributed leaderboard wallets
  - one aggregate node for ranks 26–220
- **8 existing nodes reused:** Donald J. Trump, Steven Witkoff, Witkoff Group, Binance, Bullish, Jane Street, Newsmax, Pakistan. Trump and Witkoff became drawn.
- **88 ties in a new family 9, "Trump crypto ventures" (types 61–68):**
  - by type: buy 9, deal 11, proceeds 3, role 22, leaderboard 33, 13G 4, plan 4, allegation 2
  - by confidence: filed or official 44, on-chain attributed 22, press 20, allegation 2
  - 30 drawn (filed $1M+ money ties and all roles) and 58 indexed
- **Page changes:**
  - a legend family and kind
  - a "Trump crypto" preset button
  - details lines on each node (Control, IDs, Disclosure, Sources, Money in by confidence)
  - a summary metric, a Data-as-of row, a Dating row, a TOC entry
  - the section "Trump crypto ventures" (id `crypto`), with tables for vehicles, investors, the top 25 of the leaderboard, overlap, partners/13G/plans/allegations, plus method and gap bullets
- **Policy timeline:** 19 curated rows (registry/crypto_events_*.csv). 15 are new events: 8 Truth Social posts and 7 executive or agency actions. 4 reuse existing events with new links: EO 14178, GENIUS Act, CZ pardon, and the 2025-05-22 dinner post. There are 27 new links (reason "curated match").

## Files
- `make_registry_v14.py`: the hand-built registry with a source URL, date and note for every amount and identity. It writes:
  - `registry/crypto_entities_20261208.json`
  - `evidence/crypto_investors_20261208_0813.csv`
- `registry/crypto_events_20261208_0814.csv`: curated timeline events (direction, confidence, links by registry key or `#node`).
- `build_v14_data.py`: v12/out + registry → `out/` (rows, es, ixe, dt, lay, lev, tv, ty_new.json, build_stats.json).
- `overlap_v14.py`: overlap with map lobbying firms, FARA, MAGA-4 clients (Miller, Ballard, Continental, Checkmate) and LD-2 by name, plus v12 donors. It writes `out/page_tables.json` and `evidence/crypto_overlap_20261208_0816.csv`.
- `patch_page_v11pre.py`: v12/page_v9 + out → work/page_v11_pre (ignored; rebuildable).
- `../timeline_events/build_events.py`: gained a crypto block that runs only when `CRYPTO_EVENTS` and `CRYPTO_NODES` are set, so v13 still rebuilds unchanged. `#` in quoted hashtags becomes U+FF03, because pack.py rewrites `#` to `No.`.
- `raw/`: saved sources:
  - OGE 278e for calendar 2024 and 2025
  - WLF Gold Paper and disclaimer
  - Blockworks Token Transparency Filing
  - the NYT copy of the leaderboard
  - the Sun complaint (N.D. Cal.; CourtListener cand.468319 doc 1)
  - the Hurlock second amended complaint (S.D.N.Y., CourtListener nysd.642202 doc 205.1)
  - SEC filings under raw/sec
  - press pages
- `browser_test/`: headless check under a no-eval CSP. Results are in `test_v14_out.json` and `tl_check_out.json`. The local `node_modules/grok` shim renders `{text, tone}` table cells; the v12 shim crashed on the timeline tables.

## Rebuild
```
python3 make_registry_v14.py && python3 build_v14_data.py && python3 overlap_v14.py && python3 patch_page_v11pre.py
cd ../timeline_events && CRYPTO_EVENTS=../v14/registry/crypto_events_20261208_0814.csv CRYPTO_NODES=../v14/out/build_stats.json \
  bash build_v13.sh ../v14/out ../v14/work/page_v11_pre.canvas.tsx ../v14/work/tl ../v14/page_v11.canvas.tsx 4 300 8 100 120 150 0
```

## Caveats
- **Amounts don't add up across rows:**
  - Sun's $45M is inside the $550M public-round total, and it is excluded from WLF's money-in metric.
  - The OGE proceeds come out of investors' payments.
  - The $635,068,835 CIC Digital royalty line covers NFTs and meme coins together.
- **Timeline payments for vehicles** are their proceeds to Trump entities, e.g. WLF → DT Marks DEFI. They are not lobbying payments.
- **Wallets** are named only with public attribution (the holder's own posts, or Arkham/Nansen labels cited by press). No face or image matching was used.
- **Conflicts are kept, not resolved:**
  - Sun paid $45M per his complaint, versus $75M in the press.
  - ALT5's tranche 2 is 3,533,585,650 WLFI in the 10-K and 3,584,000,000 in the 10-Q.
  - The WLF Holdco stake is 75%, then about 40%, then 38.25%.
- **Gaps:**
  - The full 220-name leaderboard is unavailable.
  - Reuters (401), Forbes and The Block (403), Bloomberg, Politico and WaPo (failed), and CoinDesk (429) were read only through search summaries or other outlets.
  - ALT5's registered-direct investors are not named.
  - The crypto share of the Newsmax deal is not disclosed.
  - MELANIA revenue is not broken out.
  - $TRUMP fee totals are press-only and not counted.
  - pmo.gov.pk failed to connect.
