      <rect x={-2000} y={-2000} width={5000} height={5000} fill="transparent" onClick={(ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (!moved.current) onSelect(null, addKey(ev)); }} />
      {ordered.map((e: Ed, j: number) => {
        const a = NODES[e.s];
        const b = NODES[e.t];
        const h = active && hi(e);
        const money = TY[e.ty][2] === "$";
        const w = money ? 0.4 + 1.6 * Math.max(0, (Math.log10(Math.max(1, e.v)) - 2) / 6) : TFAM[e.ty] === 8 ? 1.4 : 0.8;
        return <line key={j} x1={a.x} y1={a.y} x2={b.x} y2={b.y} stroke={FAM_COL[TFAM[e.ty]]} strokeOpacity={!active ? 0.35 : h ? 0.9 : 0.04} strokeWidth={w * (h ? 1.6 : 1)} strokeDasharray={e.c === 2 ? "2 3" : e.c === 1 ? "6 3" : undefined} vectorEffect="non-scaling-stroke" />;
      })}
      {shownSorted.map((i: number) => {
        const n = NODES[i];
        const r = radius(n, by) * sz;
        const me = isSel.has(i);
        const fade = active && !me && !lit.has(i);
        const common = { fill: ncol(n), fillOpacity: fade ? 0.15 : 0.92, stroke: theme.bg.base, strokeWidth: 0.6, vectorEffect: "non-scaling-stroke" as const, style: { cursor: "pointer" }, onClick: (ev: { shiftKey: boolean; metaKey: boolean; ctrlKey: boolean }) => { if (!moved.current) onSelect(i, addKey(ev)); } };
        let shape: ReactNode;
        if (n.k === "L") shape = <circle cx={n.x} cy={n.y} r={r} {...common} />;
        else if (n.k === "M") shape = <rect x={n.x - r * 0.9} y={n.y - r * 0.9} width={r * 1.8} height={r * 1.8} rx={r * 0.2} {...common} />;
        else if (n.k === "K") shape = <polygon points={`${n.x},${n.y - r * 1.2} ${n.x + r * 1.1},${n.y + r * 0.8} ${n.x - r * 1.1},${n.y + r * 0.8}`} {...common} />;
        else if (n.k === "W") shape = <polygon points={`${n.x},${n.y + r * 1.2} ${n.x + r * 1.1},${n.y - r * 0.8} ${n.x - r * 1.1},${n.y - r * 0.8}`} {...common} />;
        else if (n.k === "U") shape = <polygon points={[0, 1, 2, 3, 4, 5].map((q: number) => `${n.x + r * 1.15 * Math.cos(q * Math.PI / 3)},${n.y + r * 1.15 * Math.sin(q * Math.PI / 3)}`).join(" ")} {...common} />;
        else shape = <polygon points={`${n.x},${n.y - r * 1.2} ${n.x + r * 1.2},${n.y} ${n.x},${n.y + r * 1.2} ${n.x - r * 1.2},${n.y}`} {...common} />;
        const ring = me ? <circle cx={n.x} cy={n.y} r={r * 1.3 + 3 * z} fill="none" stroke={theme.text.primary} strokeWidth={2.5} vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} /> : multi && !fade && shared(i) ? <circle cx={n.x} cy={n.y} r={r * 1.3 + 2.5 * z} fill="none" stroke={theme.text.primary} strokeWidth={1.3} strokeDasharray="3 2" vectorEffect="non-scaling-stroke" style={{ pointerEvents: "none" }} /> : null;
        return <g key={i}>{shape}{ring}<title>{`${n.name} (${KIND[n.k]})`}</title></g>;
      })}
      {labels.map((i: number) => {
        const n = NODES[i];
        const r = radius(n, by) * sz;
        return <text key={`t${i}`} x={n.x + r * 1.3 + 4 * z} y={n.y + 3 * z} fontSize={10 * z} fontWeight={isSel.has(i) || (multi && shared(i)) ? 600 : 400} fill={theme.text.primary} stroke={theme.bg.base} strokeWidth={3 * z} paintOrder="stroke" style={{ pointerEvents: "none", fontFamily: theme.font.family }}>{tag(i)}</text>;
      })}
