# v5 notes — outside-money completeness, 2010–2026 (2026-12-01 ET)

Priority fix requested by Alex after noticing Fairshake omitted candidates such as Ruben Gallego.

## What was wrong
- `s5_graph.py` kept only the **top 5** IE targets per spender (`topk(it, 5)`).
- IEs were matched only to **current** members (`gopnames.MEM` / legislators-current). Former members (Katie Porter, Sherrod Brown) had no bioguide and were dropped.
- Only the top 30 spenders by IE-to-current-members were drawn as S nodes (affiliates could still be added via donor thresholds).
- Fairshake's IEs for Gallego were filed by **Protect Progress**, and Fairshake→affiliate transfers were not on the map, so a Fairshake selection never showed Gallego.
- IEs covered only the 2024 and 2026 cycle bulk files.

## What landed on the Page (same link)
- All Schedule E + 24/48-hour IEs from FEC `independent_expenditure_{2010..2026}.csv`, deduped by (spe_id, tran_id), highest file_num, same webform-$1M junk rule as v2.
- Every map super PAC / hybrid / IE spender now has **all** member ties, support and oppose separately (`iesup` / `ieopp`). Oppose is never counted as support.
- Candidates who **are or were** members (congress-legislators current + historical, plus FEC `cn` ids for later campaigns such as Porter's 2024 Senate run `S4CA00522`) are resolved. 369 former members were added (105 drawn if ≥$5M from map spenders or ≥$100k from the Fairshake family; the rest are indexed and appear when a spender is selected).
- Transfers between committees already on the map (itoth 2024 and 2026, types 24G/24K etc.) are drawn as `PAC or affiliate transfer`. Fairshake → Defend American Jobs $116,050,000 and Fairshake → Protect Progress $64,700,000.
- When a parent is selected, IEs its affiliates filed are shown as `IE supporting (via affiliate)` / `IE opposing (via affiliate)`. Those dollars are included in the money total if the affiliate is not also selected, and dropped if it is, so each dollar is counted once.
- Time window calendar is January 2009–December 2026, with presets for every cycle 2010–2026 and Obama / Trump / Biden / Trump-2 eras. A year bar chart sits under the selection money total.
- A coverage table is on the Page (section "Outside-money coverage").

## Validation (SSR of the exact Page source, 2026-12-01 ET)
Default high-confidence filter; "show lower-confidence ties of the selection" on.

| Case | Filer | Direction | Cycle / dates | Amount |
|---|---|---|---|---|
| Ruben Gallego (S4AZ00139) | Protect Progress (C00848440) | support | 2024 (2024-08-28 to 2024-09-18) | $10,039,655 |
| same, shown on Fairshake | via Protect Progress | support | 2024 | $10,039,655 |
| Katie Porter (S4CA00522 / P000618) | Fairshake (C00835959) | oppose | 2024 (2024-02-08 to 2024-03-02) | $10,044,813 |
| Sherrod Brown (S6OH00163 / B000944) | Defend American Jobs (C00836221) | oppose | 2026 (2026-09-21 to 2026-10-20) | $19,706,265 |
| Bernie Moreno (S4OH00192 / M001242) | Defend American Jobs | support | 2024 (2024-08-13 to 2024-09-23) | $40,134,930 |

Fairshake family vs FEC PAC summary (`webk`) independent-expenditure column:

| Committee | Cycle | FEC IE | Our IE | Coverage | Candidates / members |
|---|---|---|---|---|---|
| Fairshake | 2024 (through 2024-12-31) | $40,661,821 | $40,665,515 | 100.0% | 29 / 28 |
| Fairshake | 2026 (through 2026-10-14) | $19,412,478 | $19,274,814 | 99.3% | 9 / 6 |
| Defend American Jobs | 2024 | $57,809,174 | $57,818,913 | 100.0% | 20 / 17 |
| Defend American Jobs | 2026 | $88,319,034 | $104,941,919 | 118.8% | 47 / 35 |
| Protect Progress | 2024 | $34,535,912 | $34,523,202 | 100.0% | 21 / 18 |
| Protect Progress | 2026 | $29,197,272 | $30,242,733 | 103.6% | 45 / 34 |

2024-cycle family figures match FEC at 100%. 2026-cycle overages are mostly 24/48-hour notices filed after the PAC-summary coverage date, and the known remaining risk that a 24/48-hour notice and a later Schedule E still carry different transaction ids.

Selecting Fairshake (all time) draws Gallego, Porter, Brown and Moreno. Selecting Fairshake in the 2024 cycle draws Gallego, Porter and Moreno; Brown's IEs are 2026 and fall outside that window.

Qatar (Embassy + Foundation) is unchanged: $0 money, 4 medium-confidence FARA ties.

## Counts
- Nodes: 1,294 → 1,663 (+369 members, 105 of them drawn).
- Edges: 3,316 + 1,031 indexed = 4,347 → 7,740 + 4,964 indexed = 12,704.
- Page source: 690,718 bytes (was 335,605). Compiles and SSR-renders without errors.

## Still not done (2009 backfill of other layers)
This milestone only completed the outside-money layer and the window calendar. LDA, FEC individual/PAC gifts, travel, White House logs, FARA contacts, 990s, etc. remain 2023–2026 (or earlier dates already documented). Historical IE CSVs and itoth 2024/2026 are on the box (git-ignored raw files, fetch timestamps in `outside_money/raw/FETCH_MANIFEST.jsonl`). A full 2009 backfill of the other layers is the next milestone.

## Limitations
- Name/`cn` matching of campaign IDs for former members can still miss or, rarely, over-match; Porter's Senate id was the test case and is correct.
- itoth (transfers) is only 2024 and 2026 cycles so far; earlier cycle `oth` zips were not downloaded in this milestone.
- Party-committee transfer volume is limited to transfers that land on another map committee.
- SLF PAC's own id files almost no IEs (spending sits on affiliates); coverage of that id is near zero, which the Page explains.
- Node sizes and the partisan layout were not recomputed from scratch; new members are placed on a deterministic ring in the D/R/middle bubble and existing positions are unchanged.
- Selection money still includes money *to* the selected entity (for example Coinbase → Fairshake) as well as IEs it and its affiliates made.
- X and Instagram are inherently recent and were not backfilled.
