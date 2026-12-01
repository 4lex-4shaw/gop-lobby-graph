        {multi ? (
          <Section heading={`Combined sphere: ${sels.length} selected entities`}>
            <Text>{`${selTies.length} distinct ties link the selection to ${owner.size} other entities; ${sharedIds.length} of them are shared by two or more selections, and ${between.length} ties run between selected entities. ${selAll.length - selTies.length > 0 ? `${selAll.length - selTies.length} more ties are hidden by the current layer, confidence, dollar or party filters.` : "No ties are hidden by the current filters."} Money totals add the dollar value of money ties only, and the combined row counts each tie once.`}</Text>
            <Table columns={["#", "Selection", "Kind", "Ties", "Neighbours", "Shared neighbours", "Money in ties"]} align={["start", "start", "start", "end", "end", "end", "end"]} rows={sumRows.concat([combRow])} />
            {sharedRows.length > 0 ? (
              <Section heading={`Shared neighbours: ${sharedIds.length}`}>
                <Table columns={["Neighbour", "Kind", "Party or lean", "Tied to selections", "Ties", "Money"]} align={["start", "start", "start", "start", "end", "end"]} rows={sharedRows} />
              </Section>
            ) : null}
            {sels.map((s: number, k: number) => {
              const st = tiesOf(s).sort((a: Ed, b: Ed) => TFAM[a.ty] - TFAM[b.ty] || a.c - b.c || b.v - a.v);
              if (st.length === 0) return null;
              return (
                <Section key={s} heading={`${k + 1} · ${NODES[s].name}: ${st.length} ties, ${usd(moneyOf(st))} in money ties`}>
                  <Table columns={["Connected to", "Kind", "Layer", "Tie", "Value", "Confidence", "Also tied to"]} align={["start", "start", "start", "start", "end", "start", "start"]}
                    rows={st.slice(0, 60).map((e: Ed) => { const o = NODES[e.s === s ? e.t : e.s]; const also = isSel.has(o.i) ? `Selection ${sels.indexOf(o.i) + 1}` : (owner.get(o.i) || []).filter((x: number) => x !== k).map((x: number) => String(x + 1)).join(", "); return [nameCell(o), KIND[o.k], FAM[TFAM[e.ty]], (e.s === s ? "" : "← ") + TY[e.ty][0], fmtV(e), CONF[e.c], also]; })} />
                </Section>
              );
            })}
          </Section>
        ) : null}
