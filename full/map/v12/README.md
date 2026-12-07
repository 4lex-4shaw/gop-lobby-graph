# Map v12: Trump-controlled nonprofits and vehicles (2026-12-07 ET)

Built on v11 (commit c42b691; v11/out is read only). The page is page_v9.canvas.tsx; patch_page_v9.py builds it from v11/page_v8.canvas.tsx.

## What was added
- 13 vehicle nodes. 12 are new kind T (Trump-controlled, -directed, -chaired or -linked; gold diamond; Republican lean by control). Securing American Greatness is kind N, tagged "Trump-allied (not controlled)".
- 1572 donor nodes (kind D) for donors not already on the map. 69 existing indexed nodes became drawn because they have a $1M+ high-confidence tie.
- 5 tie types (TY 56–60): gift, settlement, pledge, named donor with no amount, and vehicle → host org (Trust for the National Mall, National Park Foundation).
- SAG → super PAC ties use the existing type 25 (FEC Schedule A, filed by the recipients).
- 197 ties are in EDGES (high confidence and $1M+, or Board of Peace pledges); DT keys at or above 7372 are shifted by 197. 1760 ties are appended to XEDGES.
- Tags added to 8 existing committees: Trump campaign, Save America, Never Surrender, the JFCs and Trump 47 (Trump-controlled); MAGA Inc. and the 2024 MAGA Inc. (Trump-allied).
- TVZ pack: per-node "Gifts to Trump vehicles" lines with sources. These are also used for the control and disclosure text on vehicle nodes.
- New page section "Trump-controlled nonprofits and vehicles" (id trump). It has the totals table, top donors, the MAGA-4 overlap, largest pledges, control evidence, listed-only items, and what is undisclosed or unavailable.

## Pipeline
1. pull_ld203.py, pull_fec_inaug2017.py and fec.py write timestamped raw pulls to raw/. The FEC key is read from /home/box/secrets and redacted in errors.
2. collect_donors.py writes evidence/donor_records_<TS>.csv from the raw pulls plus registry/donors_manual_*.json.
3. build_v12_data.py (with match_lib.py and match_donors.py) writes out/*, plus evidence/donor_matches_<TS>.csv, the per-record match log.
4. overlap_v12.py writes out/page_tables.json and evidence/overlap_<TS>.csv (donor, vehicles, $, map firms, MAGA-4 firms).
5. patch_page_v9.py builds page_v9.canvas.tsx. browser_test/test_v12.py runs the headless check (CSP without unsafe-eval).

Registry: registry/entities_20261207.json holds each vehicle's control evidence, disclosure status and sources.

## Totals
"Filed" means FEC, LD-203, 990-PF, court records, or company and White House statements. "Press" means press-reported. The 2025 inaugural figure is net of refunds.

| id | filed | press | settlements | pledged | named, no amount |
|---|---|---|---|---|---|
| INA25 | 241,471,552 | 0 | 0 | 0 | 0 |
| LIB | 50,000,000 | 82,750,000 | 53,000,000 | 0 | 1 |
| BOP | 0 | 120,000,000 | 0 | 14,200,000,000 | 4 |
| BALL | 2,500,000 | 0 | 22,000,000 | 308,870,000 | 4 |
| F250 | 9,100,000 | 2,000,000 | 0 | 0 | 18 |
| KC | 3,440,500 | 0 | 0 | 0 | 0 |
| TKCF | 250,000 | 0 | 0 | 0 | 0 |
| TRN25 | 0 | 0 | 0 | 0 | 45 |
| FTF | 2,000,000 | 0 | 0 | 0 | 1 |
| INA17 | 107,150,609 | 0 | 0 | 0 | 0 |
| LIBF | 0 | 0 | 0 | 0 | 0 |
| DJTF | 2,758,370 | 0 | 0 | 0 | 0 |
| SAG | 27,700,000 | 0 | 0 | 0 | 0 |

Donor nodes linked to lobbying clients of map firms: 267, giving $274,352,164 in gifts and settlements. Of these, 80 are clients of Ballard, Checkmate, Miller or Continental since Nov 2024, giving $140,798,053.

## Caveats
- The library's $53M listed under Trump on the Florida filing may be the same money as the ABC ($15M), Meta ($22M) and Paramount ($16M) settlements.
- Ballroom amounts are pledges from a spreadsheet leaked to the Washington Post (press-reported, medium confidence).
- Board of Peace amounts are announcements, except about $120M reported received (FT, via the Jerusalem Post).
- Name matching is described on the page. People are matched only on a unique name. Members are matched only with a Washington or home-state address.

## Unavailable
- ProPublica Trump Foundation PDFs for 2014–2019 returned 403.
- Florida FDACS did not respond. The NY AG charities registry is a JS app with no scriptable access. CA, DC and VA registries were not queried.
- Reuters returned 401; the Washington Post is paywalled; Politico was blocked. Their content was used only via public reproductions.
- No FARA filing for the Board of Peace was found.
- IRS 8871/8872 do not apply here.
