# Map v13 — page_v10.canvas.tsx (2026-12-07 ET)

v12 (f74a7fc, page_v9) plus the **Policy timeline** section (button-gated). Built by ../timeline_events/build_v13.sh (see that README). Size 1,949,338 bytes (v12 was 1,920,394; existing blobs zopfli-repacked to free 152 KB, timeline data 158.9 KB base64).

work/: build outputs — events_full.csv (all events before size cuts), links_full.csv.gz (all entity–event links), pack_stats.json / tl_stats.json (counts, what was cut), tl_method.json (method text shown on the page), posts_unreviewed.tsv.

Cut to fit the size cap (lowest relevance first): bill links where the entity's LD-2 reports cited the bill in fewer than 4 activity lines (fewer than 8 for bills cited by more than 300 entities) — 66,747 → ~24,600 bill links, 2,000 → 1,623 bills; titles truncated to 100/120/150 chars (bills / executive actions / posts). Nothing from the named, curated, country or industry tiers was cut.
