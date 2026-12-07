# v11 — evidence-based party lean (2026-12-07 ET)

v11 rebuilds the DC influence-map Page (`page_v8.canvas.tsx`, 1,801,348 bytes, under the 2 MB cap) on top of v10 (commit df21f2f).
v10 is left as it was (append-only); every v11 output lives here.

## What changed
1. **Firm lean (Group by firm).** In v10 a firm's lean was a live vote of the map lobbyists on its roster. v11 precomputes it from:
   * the full 2009–2026 LD-2 roster (`evidence/firm_roster_full_2009_2026.csv.gz`, 50,574 rows; 9,992 lobbyists; 464 of 465 registrant ids). A lobbyist's giving counts only for the years they were on that firm's roster.
   * each lobbyist's own giving: LD-203 items where the lobbyist is the contributor, with amended-report duplicates removed (327,756), plus FEC individual rows (employer matched to the firm, name matched to a roster lobbyist). Per year and party the larger of the LD-203 and FEC amounts is used, so the same gift is not counted twice.
   * the firm PAC: the largest of the registrant's LD-203, PAC lines that lobbyists reported (79,272 items), and FEC pas2 giving by committees whose connected organisation or name matches the firm.
   * employees' giving: FEC individual rows whose employer matches the firm (462,451 rows, 2010–2026 cycles), excluding memo items, ActBlue/WinRed conduit lines and non-individuals.
   * Rule: blended R share = (dollar R share + giver R share) / 2. It needs at least $25K partisan and at least 5 partisan givers; otherwise Unknown. Then ≥ 0.67 is R, ≤ 0.33 is D, and anything else is Mixed. Single items are capped at $7,000 (people) and $15,000 (PAC), which removes typos such as a $5,000,250 LD-203 line.
2. **Lobbyist lean.** `v6/build_firms_and_view.py` (~line 215) set R for everyone in the top-300 list. v11 re-derives each lobbyist's lean from their own giving (LD-203 plus FEC), using the scored-lobbyist rule from `money_all/build_money_all.py`: under $2,000 partisan gives no lean, ≥ 0.67 R share is R, ≤ 0.33 is D, and otherwise Mixed. The 324 originally scored lobbyists keep their scored lean.
3. **Organisation lean** (C committees, S super PACs, N nonprofits/527s, K clients, B bundlers):
   * A party affiliation filed with the FEC is decisive.
   * Otherwise lean is weighted by party from: FEC pas2 contributions (2010–26); independent expenditures (support counts for the candidate's party; opposing a general-election candidate counts for the other party; primary opposition is excluded); transfers to party-filed committees (2023–26); IRS 8872 Schedule B spending (by the recipient's FEC party, member party or name); 990 Schedule C; giving to super PACs whose own lean is R or D; same-name FEC committees (all-cycle names); connected PACs; and Form 3L bundling.
   * Threshold: under $5K of partisan evidence leaves the node Unknown. Otherwise the same 0.67 / 0.33 split applies, with Mixed in between.
   * Nothing is hand-labelled by name. Caucuses, agencies, congressional committees and foreign principals are not assessed. The map holds only a capped sample of member ties, so a caucus lean from it would be biased.
4. **Malformed row.** v10 `rows.txt` node 2015 (R7693) read `R|Lucas | Compton|U|…`. The v6 build wrote a registrant name containing `|` without escaping, so the lean field became " Compton". v11 writes it as `Lucas / Compton`. The v6 script itself is unchanged.
5. **Page defaults.** The time window is custom, starting 2024-10 and ending at the latest month (2026-12). The default Lobbyist display is Group by firm.
6. **Page fixes.** Duplicate React keys in firm mode are fixed by deduping collapsed selection ties against visible edges by endpoint plus type. In-house employer K nodes have no layout position, so they now go in their lean bubble in firm mode instead of sitting at (0,0). Each node's details show a "Party lean" row and a "Lean evidence" row. There is a new methods section, "How party lean is derived".

## Pipeline (run in order)
`fecmeta.py` → `run_employer_stream.sh` (uses `fec_employer_filter.py`; reads `money_all/raw/fec_bulk/indivYY.zip`) → `ld203_party.py` → `build_roster.py` (uses `nodemap.py`, `firmkeys.py`) → `build_lean.py` → `build_v11_data.py` → `lean_report.py` → `patch_page_v8.py` → `browser_test/test_v11.py`.

Not committed, because they can be rebuilt and are large: `evidence/ld203_items_2009_2026.csv.gz` (68 MB, from `ld203_party.py`) and `evidence/fecmeta.pkl` (cache from `fecmeta.py`).

## Outputs
* `evidence/lean_firms_v11.csv`, `lean_lobbyists_v11.csv`, `lean_orgs_v11.csv`: one row per node, with evidence totals.
* `evidence/lean_report_v11.json`, `lean_page_facts.json`, `lean_build_stats.json`.
* `out/rows.txt`, `lay.txt`, `lev.txt` (3,371 evidence lines), plus `es.txt`, `ixe.txt` and `dt.txt` copied from v10; `build_v11_stats.json` lists every lean change and node move by kind.
