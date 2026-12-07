  type TRow = { mo: number; ds: string; x: number; kind: string; ev: number; via: number; dir: string; basis: string; conf: string; paid: number; amt: number; cp: number };
  type TSum = { x: number; pay: number; nEv: number; nFav: number; nUnf: number; favPre: number; favPreUsd: number; unfPre: number; billPre: number; nVia: number };
  const tlAuto = sels.length === 0;
  const tlTargets: number[] = !tlOn ? [] : tlAuto
    ? (() => { const T = loadTL(); return shown.filter((i: number) => TL_MONEY_KINDS.includes(NODES[i].k) && (T.lk.has(i) || T.prof.has(i) || NODES[i].k === "R")).sort((a: number, b: number) => (NODES[b].mon || 0) - (NODES[a].mon || 0)).slice(0, 25); })()
    : sels.slice(0, 30);
  const tlKey = tlTargets.join(",");
  const tl = useMemo((): { rows: TRow[]; sums: TSum[]; targets: number[]; auto: boolean; nEvAll: number } | null => {
    if (!tlOn) return null;
    const T = loadTL();
    const lag = Math.max(0, Math.min(60, parseInt(tlLag, 10) || 0));
    const targets = tlTargets; const auto = tlAuto;
    const want = new Set<number>(targets);
    const adj = new Map<number, Ed[]>();
    ALLE.forEach((e: Ed) => { if (TY[e.ty][2] !== "$" || !DATED.has(e.i)) return; [e.s, e.t].forEach((n: number) => { if (!want.has(n)) return; const a = adj.get(n); if (a) a.push(e); else adj.set(n, [e]); }); });
    const payer = (e: Ed, x: number): boolean => { const k = NODES[x].k; if (k === "R") return e.ty === 50 && e.s === x; if (e.ty === 50) return e.t === x; if (e.ty === 8) return e.t === x && k === "K"; return e.s === x && e.ty !== 8; };
    const series = (e: Ed): [number, number][] => { const d = DATED.get(e.i); if (!d || d.k === "~") return []; const L = PLEN[d.k] || 1; const out: [number, number][] = []; for (let j = 0; j < d.m.length; j++) for (let m = d.m[j]; m < d.m[j] + L && m < NMON; m++) out.push([m, d.v[j] / L]); return out; };
    const rows: TRow[] = [];
    const sums: TSum[] = [];
    let nEvAll = 0;
    const inTy = (e: TEv): boolean => tlType === "all" || e.t === tlType;
    targets.forEach((x: number) => {
      const k = NODES[x].k;
      let pe = (adj.get(x) || []).filter((e: Ed) => payer(e, x));
      if (k === "K" && pe.some((e: Ed) => e.ty === 50)) pe = pe.filter((e: Ed) => e.ty !== 8);
      const byCp = new Map<number, Map<number, number>>();
      const all = new Map<number, number>();
      pe.forEach((e: Ed) => { const cp = e.s === x ? e.t : e.s; let m = byCp.get(cp); if (!m) { m = new Map<number, number>(); byCp.set(cp, m); } const mm = m; series(e).forEach((p: [number, number]) => { mm.set(p[0], (mm.get(p[0]) || 0) + p[1]); all.set(p[0], (all.get(p[0]) || 0) + p[1]); }); });
      const sumWin = (m: Map<number, number> | undefined, a: number, b: number): number => { if (!m) return 0; let s = 0; for (let j = Math.max(0, a); j <= b; j++) s += m.get(j) || 0; return s; };
      let pay = 0; all.forEach((v: number, m: number) => { if (m >= w0 && m <= w1) pay += v; });
      const seen = new Set<number>();
      const evs: { e: number; via: number; dir: string; basis: string; conf: string }[] = [];
      const own = T.lk.get(x) || [];
      own.forEach((l: TLink) => { const fl = TL_FLAG[l.f] || ["b", "0"]; const nt = T.notes.get(x + "." + l.e); const w = nt !== undefined ? T.why[nt] || "" : ""; const conf = fl[0] === "b" ? "High" : w.charAt(0) === "h" ? "High" : w.charAt(0) === "m" ? "Medium" : "Low"; const basis = fl[0] === "b" ? "This entity's LD-2 reports named the bill before it passed (position not disclosed)" : (fl[0] === "n" ? "Names the entity" : fl[0] === "m" ? "Curated match (MRB-11)" : "Targets the principal's country") + (w.length > 1 ? `: ${w.slice(1)}` : ""); seen.add(l.e); evs.push({ e: l.e, via: -1, dir: fl[1], basis, conf }); });
      if (tlInd && TL_INDK.includes(k) && !TL_NP.test(NODES[x].sub)) (T.prof.get(x) || []).filter((c: string) => !TL_NOIND.has(c)).forEach((c: string) => (T.ind.get(c) || []).forEach((i: number) => { if (seen.has(i)) return; const cd = T.ev[i].codes.find((p: [string, string]) => p[0] === c); if (!cd || cd[1] === "0") return; seen.add(i); evs.push({ e: i, via: -1, dir: cd[1], basis: `Industry (${TL_ISS[c] || c}, one of this entity's main LD-2 issue codes): ${T.ev[i].rids.map((r: number) => T.rat[r]).filter((s: string) => s).join("; ")}`, conf: "Low" }); }));
      if (k === "R" || k === "L" || k === "P" || k === "V") {
        const cps = Array.from(byCp.keys()).filter((c: number) => NODES[c].k === "K" || NODES[c].k === "F").sort((a: number, b: number) => sumWin(byCp.get(b), w0, w1) - sumWin(byCp.get(a), w0, w1)).slice(0, 15);
        cps.forEach((c: number) => (T.lk.get(c) || []).forEach((l: TLink) => { const fl = TL_FLAG[l.f] || ["b", "0"]; evs.push({ e: l.e, via: c, dir: fl[1], basis: `Via client ${NODES[c].name}: ` + (fl[0] === "b" ? "the client's LD-2 reports named the bill before it passed" : fl[0] === "n" ? "names the client" : fl[0] === "m" ? "curated match (MRB-11)" : "targets the principal's country"), conf: fl[0] === "b" ? "High" : "Medium" }); }));
      }
      const s: TSum = { x, pay, nEv: 0, nFav: 0, nUnf: 0, favPre: 0, favPreUsd: 0, unfPre: 0, billPre: 0, nVia: 0 };
      const favMonths = new Set<number>();
      evs.forEach((v: { e: number; via: number; dir: string; basis: string; conf: string }) => {
        const E = T.ev[v.e];
        if (E.mo < w0 || E.mo > w1 || !inTy(E)) return;
        const src = v.via >= 0 ? byCp.get(v.via) : all;
        const paid = sumWin(src, E.mo - lag, E.mo);
        s.nEv++; if (v.via >= 0) s.nVia++; if (v.dir === "+") s.nFav++; if (v.dir === "-") s.nUnf++;
        if (paid > 0) { if (v.dir === "+") { s.favPre++; for (let j = Math.max(0, E.mo - lag); j <= E.mo; j++) if (src && src.get(j)) favMonths.add(j * 100000 + (v.via + 1)); } if (v.dir === "-") s.unfPre++; if (v.basis.indexOf("LD-2") >= 0 && E.t === "L") s.billPre++; }
        if (tlFav && v.dir !== "+") return;
        rows.push({ mo: E.mo, ds: E.ds, x, kind: "ev", ev: v.e, via: v.via, dir: v.dir, basis: v.basis, conf: v.conf, paid, amt: 0, cp: -1 });
      });
      favMonths.forEach((key: number) => { const j = Math.floor(key / 100000); const via = (key % 100000) - 1; const src = via >= 0 ? byCp.get(via) : all; s.favPreUsd += (src && src.get(j)) || 0; });
      if (tlPay) {
        const q = new Map<number, Map<number, number>>();
        byCp.forEach((m: Map<number, number>, cp: number) => m.forEach((v: number, mo: number) => { if (mo < w0 || mo > w1) return; const qk = mo - (mo % 3); let qq = q.get(qk); if (!qq) { qq = new Map<number, number>(); q.set(qk, qq); } qq.set(cp, (qq.get(cp) || 0) + v); }));
        q.forEach((qq: Map<number, number>, qk: number) => { let tot = 0; const top: [number, number][] = []; qq.forEach((v: number, cp: number) => { tot += v; top.push([cp, v]); }); top.sort((a: [number, number], b: [number, number]) => b[1] - a[1]); if (tot >= 1) rows.push({ mo: qk, ds: MONTHS[qk], x, kind: "pay", ev: -1, via: top.length, dir: "", basis: top.slice(0, 3).map((p: [number, number]) => `${NODES[p[0]].name} ${usd(p[1])}`).join("; "), conf: "", paid: 0, amt: tot, cp: top[0][0] }); });
      }
      nEvAll += s.nEv;
      sums.push(s);
    });
    rows.sort((a: TRow, b: TRow) => a.mo - b.mo || (a.kind === b.kind ? 0 : a.kind === "pay" ? -1 : 1) || a.ds.localeCompare(b.ds));
    return { rows, sums, targets, auto, nEvAll };
  }, [tlOn, tlKey, w0, w1, tlLag, tlType, tlFav, tlInd, tlPay]);
  const tlLink = (href: string, label: string): ReactNode => <a href={href} target="_blank" rel="noreferrer" style={{ color: theme.text.accent }}>{label}</a>;
  const tlPayLabel = (x: number, cp: number, n: number): string => { const kx = NODES[x].k; const who = n > 1 ? `${n} ${kx === "R" ? "clients" : "recipients"}` : NODES[cp].name; return kx === "R" ? `LD-2 income from ${who}` : kx === "K" && (NODES[cp].k === "R" || NODES[cp].k === "L") ? `Paid ${who} (LD-2 lobbying)` : `Paid or gave to ${who}`; };
