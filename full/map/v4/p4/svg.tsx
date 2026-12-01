function NetworkSvg(props: { view: View; setView: (v: View) => void; edges: Ed[]; shown: number[]; sels: number[]; lit: Set<number>; hi: (e: Ed) => boolean; below: (e: Ed) => boolean; ev: (e: Ed) => number; owner: Map<number, number[]>; onSelect: (i: number | null, add: boolean) => void; by: string; theme: Theme }) {
  const { view, setView, edges, shown, sels, lit, hi, below, ev, owner, onSelect, by, theme } = props;
  const ref = useRef<SVGSVGElement>(null);
  const viewRef = useRef<View>(view);
  viewRef.current = view;
  const drag = useRef<{ x: number; y: number; vx: number; vy: number; moved: boolean } | null>(null);
  const moved = useRef<boolean>(false);
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const h = (e: WheelEvent) => {
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault();
      const rect = el.getBoundingClientRect();
      const fx = (e.clientX - rect.left) / rect.width;
      const fy = (e.clientY - rect.top) / rect.height;
      const v = viewRef.current;
      const w = Math.min(1400, Math.max(60, v.w * (e.deltaY > 0 ? 1.15 : 1 / 1.15)));
      setView({ x: v.x + fx * (v.w - w), y: v.y + fy * (v.h - w * 0.7), w, h: w * 0.7 });
    };
    el.addEventListener("wheel", h, { passive: false });
    return () => el.removeEventListener("wheel", h);
  }, [setView]);
  const z = view.w / 1000;
  const sz = Math.sqrt(z);
  const active = sels.length > 0;
  const multi = sels.length > 1;
  const isSel = new Set<number>(sels);
  const hiEdges = active ? edges.filter((e: Ed) => hi(e)) : [];
  const loEdges = active ? edges.filter((e: Ed) => !hi(e)) : edges;
  const shownSorted = shown.slice().sort((a: number, b: number) => radius(NODES[a], by) - radius(NODES[b], by));
  const shownSet = new Set<number>(shown);
  const litNb = Array.from(lit).filter((i: number) => !isSel.has(i) && shownSet.has(i));
  const shared = (i: number): boolean => (owner.get(i) || []).length > 1;
  const labels = active ? sels.filter((i: number) => shownSet.has(i)).concat(litNb.filter((i: number) => multi && shared(i)), litNb.filter((i: number) => !(multi && shared(i)))).slice(0, multi ? 80 : 61) : shownSorted.slice(-30);
  const addKey = (ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }): boolean => ev.shiftKey || ev.metaKey || ev.ctrlKey;
  const tag = (i: number): string => {
    if (!multi) return NODES[i].name;
    const k = sels.indexOf(i);
    if (k >= 0) return `${k + 1} · ${NODES[i].name}`;
    const o = owner.get(i) || [];
    return o.length > 1 ? `${NODES[i].name} ◆${o.map((s: number) => s + 1).join("+")}` : o.length === 1 ? `${NODES[i].name} · ${o[0] + 1}` : NODES[i].name;
  };
  const ew = (e: Ed): number => TY[e.ty][2] === "$" ? 0.4 + 1.6 * Math.max(0, (Math.log10(Math.max(1, ev(e))) - 2) / 6) : TFAM[e.ty] === 8 ? 1.4 : 0.8;
  const dash = (e: Ed): string | undefined => e.c === 2 ? "2 3" : e.c === 1 ? "6 3" : undefined;
  const nodeEl = (i: number, faded: boolean) => {
    const n = NODES[i];
    const r = radius(n, by) * sz;
    const me = isSel.has(i);
    const common = { fill: ncol(n), fillOpacity: faded ? 0.12 : 0.95, stroke: theme.bg.base, strokeWidth: 0.6, vectorEffect: "non-scaling-stroke" as const, style: { cursor: "pointer" }, onClick: (ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (!moved.current) onSelect(i, addKey(ev)); } };
    let shape: ReactNode;
    if (n.k === "L") shape = <circle cx={n.x} cy={n.y} r={r} {...common} />;
    else if (n.k === "M") shape = <rect x={n.x - r * 0.9} y={n.y - r * 0.9} width={r * 1.8} height={r * 1.8} rx={r * 0.2} {...common} />;
    else if (n.k === "K") shape = <polygon points={`${n.x},${n.y - r * 1.2} ${n.x + r * 1.1},${n.y + r * 0.8} ${n.x - r * 1.1},${n.y + r * 0.8}`} {...common} />;
    else if (n.k === "W") shape = <polygon points={`${n.x},${n.y + r * 1.2} ${n.x + r * 1.1},${n.y - r * 0.8} ${n.x - r * 1.1},${n.y - r * 0.8}`} {...common} />;
    else if (n.k === "U") shape = <polygon points={[0, 1, 2, 3, 4, 5].map((q: number) => `${n.x + r * 1.15 * Math.cos(q * Math.PI / 3)},${n.y + r * 1.15 * Math.sin(q * Math.PI / 3)}`).join(" ")} {...common} />;
    else shape = <polygon points={`${n.x},${n.y - r * 1.2} ${n.x + r * 1.2},${n.y} ${n.x},${n.y + r * 1.2} ${n.x - r * 1.2},${n.y}`} {...common} />;
    const ring = me ? <circle cx={n.x} cy={n.y} r={r * 1.3 + 3 * z} fill="none" stroke={theme.text.primary} strokeWidth={2.5} vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} /> : multi && !faded && shared(i) ? <circle cx={n.x} cy={n.y} r={r * 1.3 + 2.5 * z} fill="none" stroke={theme.text.primary} strokeWidth={1.3} strokeDasharray="3 2" vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} /> : null;
    return <g key={i}>{shape}{ring}<title>{`${n.name} (${KIND[n.k]})`}</title></g>;
  };
  return (
    <svg ref={ref} viewBox={`${view.x} ${view.y} ${view.w} ${view.h}`} width="100%" style={{ display: "block", border: `1px solid ${theme.border.default}`, borderRadius: 12, background: theme.bg.base, cursor: "grab", userSelect: "none" }}
      onPointerDown={(e: PointerEvent<SVGSVGElement>) => { drag.current = { x: e.clientX, y: e.clientY, vx: view.x, vy: view.y, moved: false }; }}
      onPointerMove={(e: PointerEvent<SVGSVGElement>) => {
        const d = drag.current;
        if (!d || !ref.current) return;
        const dx = e.clientX - d.x;
        const dy = e.clientY - d.y;
        if (Math.abs(dx) + Math.abs(dy) > 4) d.moved = true;
        if (!d.moved) return;
        const s = view.w / ref.current.getBoundingClientRect().width;
        setView({ x: d.vx - dx * s, y: d.vy - dy * s, w: view.w, h: view.h });
      }}
      onPointerUp={() => { moved.current = drag.current ? drag.current.moved : false; drag.current = null; }}
      onPointerLeave={() => { drag.current = null; }}>
      <rect x={-2000} y={-2000} width={5000} height={5000} fill="transparent" onClick={(ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (!moved.current) onSelect(null, addKey(ev)); }} />
      {(["D", "X", "R"] as string[]).map((c: string) => { const b = BUB[c]; return <g key={c} style={{ pointerEvents: "none" }}><ellipse cx={b[0]} cy={b[1]} rx={b[2] + 14} ry={b[3] + 14} fill={theme.fill.hover} stroke={theme.border.weak} strokeWidth={1} vectorEffect="non-scaling-stroke" /><text x={b[0]} y={b[1] - b[3] - 22} textAnchor="middle" fontSize={c === "X" ? 11 : 14} fontWeight={600} fill={theme.text.tertiary} style={{ fontFamily: theme.font.family }}>{c === "D" ? "Democratic" : c === "R" ? "Republican" : "Independent, mixed, non-partisan"}</text></g>; })}
      {loEdges.map((e: Ed) => <line key={`e${e.i}`} x1={NODES[e.s].x} y1={NODES[e.s].y} x2={NODES[e.t].x} y2={NODES[e.t].y} stroke={FAM_COL[TFAM[e.ty]]} strokeOpacity={active ? 0.05 : 0.35} strokeWidth={ew(e)} strokeDasharray={dash(e)} vectorEffect="non-scaling-stroke" />)}
      {shownSorted.filter((i: number) => active && !isSel.has(i) && !lit.has(i)).map((i: number) => nodeEl(i, true))}
      {hiEdges.map((e: Ed) => <line key={`c${e.i}`} x1={NODES[e.s].x} y1={NODES[e.s].y} x2={NODES[e.t].x} y2={NODES[e.t].y} stroke={theme.bg.base} strokeOpacity={0.85} strokeWidth={Math.max(2.2, ew(e) * 1.9) + 2.5} vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} />)}
      {hiEdges.map((e: Ed) => <line key={`h${e.i}`} x1={NODES[e.s].x} y1={NODES[e.s].y} x2={NODES[e.t].x} y2={NODES[e.t].y} stroke={FAM_COL[TFAM[e.ty]]} strokeOpacity={below(e) ? 0.6 : 1} strokeWidth={Math.max(2.2, ew(e) * 1.9)} strokeDasharray={below(e) ? "4 4" : dash(e)} vectorEffect="non-scaling-stroke"><title>{`${NODES[e.s].name} → ${NODES[e.t].name}: ${TY[e.ty][0]}${below(e) ? ` (${CONF[e.c].toLowerCase()} confidence, below the filter)` : ""}`}</title></line>)}
      {shownSorted.filter((i: number) => !active || isSel.has(i) || lit.has(i)).map((i: number) => nodeEl(i, false))}
      {labels.map((i: number) => {
        const n = NODES[i];
        const r = radius(n, by) * sz;
        return <text key={`t${i}`} x={n.x + r * 1.3 + 4 * z} y={n.y + 3 * z} fontSize={10 * z} fontWeight={isSel.has(i) || (multi && shared(i)) ? 600 : 400} fill={theme.text.primary} stroke={theme.bg.base} strokeWidth={3 * z} paintOrder="stroke" style={{ pointerEvents: "none", fontFamily: theme.font.family }}>{tag(i)}</text>;
      })}
    </svg>
  );
}
