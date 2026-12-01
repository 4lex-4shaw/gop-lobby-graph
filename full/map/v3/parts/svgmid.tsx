  const z = view.w / 1000;
  const sz = Math.sqrt(z);
  const active = sels.length > 0;
  const multi = sels.length > 1;
  const isSel = new Set<number>(sels);
  const ordered = !active ? edges : edges.filter((e: Ed) => !hi(e)).concat(edges.filter((e: Ed) => hi(e)));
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
