      <Section heading="Policy timeline" id="timeline">
        <Text>{"A separate view that lines up the selected entities' lobbying payments and donations (dated money ties from the map) with high-relevance policy events: bills that passed or became law, executive orders and other presidential actions, and Trump posts. It uses the map's selection and time window. Nothing is computed until you click the button."}</Text>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "flex-end" }}>
          <Button label={tlOn ? "Hide policy timeline" : "Show policy timeline"} onClick={() => setTlOn(!tlOn)} />
          {tlOn ? <div style={{ width: 150 }}><Input label="Lag window (months)" type="number" value={tlLag} onChange={(v: string) => setTlLag(v)} /></div> : null}
          {tlOn ? <Segmented value={tlType} onChange={(v: string) => setTlType(v)} options={[{ value: "all", label: "All events" }, { value: "L", label: "Legislation" }, { value: "E", label: "Executive" }, { value: "P", label: "Trump posts" }]} /> : null}
          {tlOn ? <Toggle label="Favorable only" value={tlFav} onChange={(v: boolean) => setTlFav(v)} /> : null}
          {tlOn ? <Toggle label="Industry-level events" value={tlInd} onChange={(v: boolean) => setTlInd(v)} /> : null}
          {tlOn ? <Toggle label="Show payments" value={tlPay} onChange={(v: boolean) => setTlPay(v)} /> : null}
        </div>
        {tl ? (
          <div style={{ display: "flex", flexDirection: "column", gap: 16 }}>
            <Text>{`${tl.auto ? `No entities are selected, so this covers the ${tl.targets.length} largest visible entities that have policy links or dated money.` : `${tl.targets.length} selected ${tl.targets.length === 1 ? "entity" : "entities"}.`} Window ${winLabel}; ${tl.nEvAll.toLocaleString("en-US")} events. A payment counts as "before" an event when it falls in the same month or the ${tlLag} months before it. This is a sequence of public records, not evidence that a payment caused an outcome.`}</Text>
            <Table columns={["Entity", "Payments in window", "Events", "Favorable", "Unfavorable", `Favorable with payment in prior ${tlLag} mo`, "$ paid in those windows", `Unfavorable with prior payment`, "Lobbied bills passed after payment", "Events via clients"]} align={["start", "end", "end", "end", "end", "end", "end", "end", "end", "end"]}
              rows={tl.sums.slice().sort((a: TSum, b: TSum) => b.favPreUsd - a.favPreUsd || b.nEv - a.nEv).map((s: TSum) => [nameCell(NODES[s.x]), usd(s.pay), String(s.nEv), String(s.nFav), String(s.nUnf), String(s.favPre), usd(s.favPreUsd), String(s.unfPre), String(s.billPre), String(s.nVia)])} />
            {tl.rows.length > 0 ? (
              <Table columns={["Date", "Entity", "Type", "Event or payment", "Direction", "Basis", "Confidence", `Paid in prior ${tlLag} mo`]} align={["start", "start", "start", "start", "start", "start", "start", "end"]}
                rows={tl.rows.slice(0, tlMax).map((r: TRow) => {
                  if (r.kind === "pay") return [`${r.ds.slice(0, 4)} Q${Math.floor(parseInt(r.ds.slice(5, 7), 10) / 3) + 1}`, NODES[r.x].name, "Payment", tlPayLabel(r.x, r.cp, r.via), "", r.via > 1 ? `Quarter total; largest: ${r.basis}` : "Quarter total of dated money ties on the map", "", usd(r.amt)];
                  const E = loadTL().ev[r.ev];
                  return [E.ds, NODES[r.x].name, `${TL_TYPE[E.t] || E.t}${E.sub ? ` · ${TL_SUBL[E.sub] || E.sub}` : ""}`, <span key={r.ev}>{E.title} {tlLink(E.url, "source")}</span>, r.dir === "+" ? { text: "Favorable", tone: "success" } : r.dir === "-" ? { text: "Unfavorable", tone: "warning" } : "Neutral or undetermined", r.basis, r.conf, r.paid > 0 ? usd(r.paid) : "—"];
                })} />
            ) : null}
            {tl.rows.length > tlMax ? <Button label={`Show ${Math.min(250, tl.rows.length - tlMax)} more of ${tl.rows.length - tlMax}`} onClick={() => setTlMax(tlMax + 250)} /> : null}
            <BulletList items={TL_METHOD} />
          </div>
        ) : null}
      </Section>
