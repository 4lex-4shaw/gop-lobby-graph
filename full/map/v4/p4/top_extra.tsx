const PRESETS: Record<string, number[]> = { all: [0, 71], c24: [24, 47], c26: [48, 71], y23: [24, 35], y24: [36, 47], y25: [48, 59], y26: [60, 71] };
const DATING: string[][] = [
  ["Direct contributions", "FEC receipt date and LD-203 contribution date, item by item", "Each item is capped at $7,000 before it is added; LD-203 items to party committees count ×0.5 and PAC-sourced LD-203 items ×0.5, then ×0.5 again in the pair total, as in the all-time score. FEC memo rows, low-confidence matches and party committees are excluded, and LD-203 items that repeat an FEC row are dropped."],
  ["PAC indirect (pro rata)", "The lobbyist's own PAC contribution dates (approximate)", "The pro-rata amount is spread over the months of the lobbyist's PAC gifts."],
  ["JFC transfers (pro rata)", "The lobbyist's gifts to that JFC in the cycle", "Credited amounts follow those gift months; with no dated gift, they are spread over the 24 months of the cycle."],
  ["Lobbyist → PAC, Committee → member", "FEC receipt date; FEC Schedule B (pas2) date", "Summed by month."],
  ["Form 3L bundling", "Half-year report period", "Spread evenly over its 6 months."],
  ["LD-2 $ share, client → bill, client → agency", "LD-2 report quarter", "Spread evenly over the quarter's 3 months."],
  ["FARA contacts and contributions", "Statement stamp date; contribution date", "Summed by month. Principal → registrant and agent ties use the registration-to-termination span."],
  ["IEs supporting or opposing", "Dissemination date, else expenditure date", "Summed by month."],
  ["Lobbyist, client and 527 money to super PACs or 527s", "FEC receipt date; IRS 8872 date", "Summed by month. Nonprofit → super PAC totals are by cycle and spread over its 24 months."],
  ["990 grants and Schedule C", "Tax period", "Spread over the 12 months ending at the tax-period end."],
  ["Testimony, OIRA meetings, stock trades, travel, X, Instagram", "Hearing, meeting, transaction, departure or post date", "Counted by month. Senate trips and CODELs carry only years and are spread over them; org testimony and White House visit matches use their first-to-last span."],
  ["Undated", "PAC officer, bundler's lobbyist, member's-bills reach, bill sponsor and committee, revolving door, 990 officers, board interlocks, committee seats, cosponsorship, caucuses, dockets, holdings", "Always shown and marked Undated. Holdings are left out of window money totals."],
];
