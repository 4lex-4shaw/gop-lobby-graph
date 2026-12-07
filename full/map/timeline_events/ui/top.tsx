// ---- Policy timeline (v13). Decoded only when the reader clicks "Show policy timeline".
type TEv = { d: number; mo: number; ds: string; t: string; sub: string; title: string; url: string; codes: [string, string][]; rids: number[] };
type TLink = { e: number; f: string };
type TLData = { ev: TEv[]; rat: string[]; why: string[]; lk: Map<number, TLink[]>; notes: Map<string, number>; prof: Map<number, string[]>; ind: Map<string, number[]>; built: string };
let TL_CACHE: TLData | null = null;
const TL_D0 = Date.UTC(2009, 0, 1);
const TL_BT: Record<string, string> = { h: "house-bill", s: "senate-bill", j: "house-joint-resolution", k: "senate-joint-resolution" };
const TL_MS: Record<string, string> = { law: "Became law", veto: "Vetoed", both: "Passed both chambers", house: "Passed House", senate: "Passed Senate" };
const TL_BN: Record<string, string> = { h: "H.R.", s: "S.", j: "H.J.Res.", k: "S.J.Res." };
const TL_SUBL: Record<string, string> = { law: "Law", veto: "Veto", both: "Passed Congress", house: "Passed House", senate: "Passed Senate" };
function tlUrl(s: string): string {
  const c = s.charAt(0), r = s.slice(1);
  if (c === "c") { const m = /^(\d+)([hsjk])(\d+)$/.exec(r); if (m) return `https://www.congress.gov/bill/${m[1]}th-congress/${TL_BT[m[2]]}/${m[3]}`; }
  if (c === "f") return `https://www.federalregister.gov/d/${r}`;
  if (c === "t") return `https://truthsocial.com/@realDonaldTrump/${r}`;
  if (c === "x") return `https://x.com/realDonaldTrump/status/${r}`;
  return r;
}
function loadTL(): TLData {
  if (TL_CACHE) return TL_CACHE;
  const S = gunzipStr(TLZ).split("\n~\n");
  const subs = S[1].split("\n");
  const ev: TEv[] = S[4].split("\n").filter((l: string) => l.length > 0).map((l: string) => {
    const a = l.split("|");
    const d = parseInt(a[0], 36);
    const dt = new Date(TL_D0 + d * 86400000);
    const codes: [string, string][] = [];
    for (let k = 0; k + 4 <= a[4].length; k += 4) codes.push([a[4].slice(k, k + 3), a[4].charAt(k + 3)]);
    const sub = subs[parseInt(a[1].slice(1), 36)] || "";
    let title = a[2];
    if (title.charAt(0) === "#") {
      const k = title.indexOf("#", 1); const pl = title.slice(1, k); const bm = /^c\d+([hsjk])(\d+)$/.exec(a[3]);
      title = `${TL_MS[sub] || sub}${pl ? ` (P.L. ${pl})` : ""}: ${bm ? `${TL_BN[bm[1]]} ${bm[2]}, ` : ""}${title.slice(k + 1)}`;
    }
    return { d, mo: (dt.getUTCFullYear() - 2009) * 12 + dt.getUTCMonth(), ds: dt.toISOString().slice(0, 10), t: a[1].charAt(0), sub, title, url: tlUrl(a[3]), codes, rids: a[5] ? a[5].split(".").map((x: string) => parseInt(x, 36)) : [] };
  });
  const lk = new Map<number, TLink[]>();
  S[5].split("\n").forEach((l: string) => {
    const k = l.indexOf(":"); if (k < 0) return;
    let p = 0; const out: TLink[] = [];
    l.slice(k + 1).split(",").forEach((it: string) => { const m = /^([0-9a-z]+)([A-H]?)$/.exec(it); if (!m) return; p += parseInt(m[1], 36); out.push({ e: p, f: m[2] }); });
    lk.set(parseInt(l.slice(0, k), 36), out);
  });
  const notes = new Map<string, number>();
  S[6].split("\n").forEach((l: string) => { const a = l.split("."); if (a.length === 3) notes.set(parseInt(a[0], 36) + "." + parseInt(a[1], 36), parseInt(a[2], 36)); });
  const prof = new Map<number, string[]>();
  let pn = 0;
  const PL = S[7].split("\n");
  const PC = PL[0].split(",");
  PL.slice(1).forEach((l: string) => { const k = l.indexOf(":"); if (k < 0) return; pn += parseInt(l.slice(0, k), 36); const cs: string[] = []; for (let j = k + 1; j < l.length; j++) cs.push(PC[parseInt(l.charAt(j), 36)]); prof.set(pn, cs); });
  const ind = new Map<string, number[]>();
  ev.forEach((e: TEv, i: number) => e.codes.forEach((c: [string, string]) => { if (c[1] === "0") return; const a = ind.get(c[0]); if (a) a.push(i); else ind.set(c[0], [i]); }));
  TL_CACHE = { ev, rat: S[2].split("\n"), why: S[3].split("\n"), lk, notes, prof, ind, built: S[0].split("|")[1] || "" };
  return TL_CACHE;
}
const TL_ISS: Record<string, string> = { FIN: "financial services", BAN: "banking", RET: "retirement", FIR: "firearms", FUE: "fuel, oil and gas", ENG: "energy", NAT: "natural resources and mining", UTI: "utilities", AUT: "automotive", ENV: "environment", CAW: "clean air and water", PHA: "pharmaceuticals", HCR: "health care", MMM: "Medicare and Medicaid", INS: "insurance", MED: "medical research and devices", FOO: "food industry", BEV: "beverages", CPI: "computers and IT", SCI: "science and technology", TEC: "telecommunications", IMM: "immigration", EDU: "education", DEF: "defense", AER: "aerospace", AVI: "aviation", MAR: "maritime", AGR: "agriculture", LBR: "labor", TRD: "trade", TAR: "tariff bills", MAN: "manufacturing", SPO: "sports", TOB: "tobacco", TAX: "taxation", SMB: "small business", TRA: "transportation", ROD: "roads and highways", HOU: "housing", RES: "real estate", GOV: "government issues" };
const TL_TYPE: Record<string, string> = { L: "Legislation", E: "Executive action", P: "Trump post" };
const TL_FLAG: Record<string, [string, string]> = { "": ["b", "0"], A: ["n", "+"], B: ["n", "-"], C: ["n", "0"], D: ["m", "+"], E: ["m", "-"], F: ["m", "0"], G: ["c", "+"], H: ["c", "-"] };
const TL_MONEY_KINDS = "KFRNSBCPVLD";
// Industry-level matches only for companies, trade groups and foreign principals, and only on issue codes where a rule's direction is the industry's side.
// Advocacy codes (environment, labor, immigration, education, guns, government) are lobbied from both sides, so they are left out.
const TL_INDK = "KFBD";
const TL_NP = /501\(c\)\((3|4|5)\)|\b527\b|labor union|political organization/i;
const TL_NOIND = new Set<string>(["ENV", "CAW", "LBR", "IMM", "EDU", "FIR", "GOV"]);
