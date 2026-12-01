        {matches.length > 0 ? (
          <div style={{ display: "flex", flexDirection: "column", gap: 8 }}>
            <Text>{`${allMatches.length} ${allMatches.length === 1 ? "entity matches" : "entities match"} “${q.trim()}”${allMatches.length > matches.length ? `; the first ${matches.length} are listed` : ""}. Switch on as many as you like to map their ties together.`}</Text>
            <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 18px" }}>{matches.map((n: Nd) => <Toggle key={n.i} label={`${n.name} · ${KIND[n.k]}${n.d ? "" : n.px ? " · indexed" : " · indexed, no ties"}`} value={isSel.has(n.i)} onChange={(v: boolean) => { setHl("all"); setSels(v ? (sels.indexOf(n.i) >= 0 ? sels : sels.concat([n.i])) : sels.filter((s: number) => s !== n.i)); }} />)}</div>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
              <Button label={matches.length === allMatches.length ? `Select all ${matches.length} matches` : `Select all ${matches.length} listed matches`} onClick={selectAll} />
              <Button label="Show selection on map" variant="primary" onClick={() => { fitSel(); setQ(""); scrollMap(); }} />
              <Button label="Close results" onClick={() => setQ("")} />
            </div>
          </div>
        ) : null}
        {sels.length > 0 ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "flex-end" }}>
            <div style={{ display: "flex", flexWrap: "wrap", gap: 8, alignItems: "center", flex: "1 1 320px" }}>
              <span style={{ color: theme.text.secondary, fontSize: 13 }}>{`Selected (${sels.length})`}</span>
              {sels.map((s: number, k: number) => <span key={s} style={{ display: "inline-flex", alignItems: "center", gap: 2, border: `1.5px solid ${theme.text.primary}`, borderRadius: 9999, padding: "2px 2px 2px 10px", fontSize: 13, color: theme.text.primary }}>{`${multi ? `${k + 1} · ` : ""}${NODES[s].name}`}<span role="button" aria-label={`Remove ${NODES[s].name}`} title="Remove" onClick={() => toggleSel(s)} style={{ cursor: "pointer", padding: "0 8px", color: theme.text.secondary }}>×</span></span>)}
            </div>
            {multi ? <div style={{ minWidth: 190 }}><Select label="Highlight ties of" value={hl} onChange={(v: string) => setHl(v)} options={[{ value: "all", label: "All selections" }, { value: "shared", label: "Shared neighbours only" }].concat(sels.map((s: number, k: number) => ({ value: String(k), label: `${k + 1} · ${NODES[s].name}` })))} /></div> : null}
            {cl < 2 && selAll.some((e: Ed) => e.c > cl) ? <Button label="Include medium and low ties" onClick={() => setConf("2")} /> : null}
            <Button label="Fit selection" onClick={fitSel} />
            <Button label="Clear selection" onClick={() => setSels([])} />
          </div>
        ) : null}
