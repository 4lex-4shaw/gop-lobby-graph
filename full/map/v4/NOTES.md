# v4 notes (2026-12-01 ET)
- s8_dated.py -> map_v4_dated.json (monthly series per Page edge, base month 2021-01=0, scaled to edge value); enc_dated.py -> dated_enc.txt (~93KB)
  encoding: idx36 + KIND (D exact monthly, A approx via lobbyist PAC-gift dates, Q quarter(3), H half-year(6), Y year(12), C cycle(24), T tax-year spread monthly, ~ range m0m1) + entries month-char+value36 joined by ','

## Tests (SSR via bun renderToString of the exact Page source, 2026-12-01 ET)
Default filters (confidence = high only; "show lower-confidence ties for the selection" on).
- Qatar (Embassy #801 + Qatar Foundation #817): $0 money in every window (the map holds no dated money ties for them; their ties are 4 FARA principal->registrant spans, all medium confidence, drawn dashed/faded).
  - All time: 4 ties (Mercury Public Affairs, Cornerstone Government Affairs, BGR Government Affairs, Venable).
  - 2024 cycle (2023-01..2024-12): 2 ties (Mercury, BGR); 2 outside the window (Cornerstone from 2025-03, Venable from 2026-03).
  - 2026 cycle: 4 ties.
- "national association" (9 matches): total counted once
  - All time $79,606,477 (53 ties; 6 below filter)
  - 2024 cycle $23,421,520 (40 ties; 13 outside window)
  - 2026 cycle $56,184,957 (45 ties; 8 outside window)
  - 2025 $18,059,247 (42 ties)
  - 2024 + 2026 cycles = all time exactly (no undated money for this selection).
  - Per selection, all time / 2024c / 2026c: NAR $72,328,417 / $20,162,411 / $52,166,006; IAFF $1,100,000 / $0 / $1,100,000; NAR Congressional Fund $44,200,000 / $0 / $44,200,000; NAB $33,000 / $0 / $33,000; National Association of Broadcasters (second record) $5,967,560 / $3,134,109 / $2,833,451; National Association for Gun Rights $177,500 / $125,000 / $52,500; NAM, NAHB, NAR (third record) $0.
  - Per-selection figures overlap (ties between selected entities, e.g. NAR -> its super PAC) so they sum above the total.
Readback checks: Page source == v4.tsx; rows 1294/1294, edges 3316/3316, IXE, LAY and DT all match files.
