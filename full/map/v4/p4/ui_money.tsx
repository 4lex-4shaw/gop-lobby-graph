        {sels.length > 0 ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: "10px 32px", alignItems: "flex-end", padding: "14px 18px", border: `1px solid ${theme.border.default}`, borderRadius: 12 }}>
            <div style={{ minWidth: 220 }}>
              <div style={{ fontSize: theme.font.metric.fontSize, lineHeight: theme.font.metric.lineHeight, fontWeight: 600, color: theme.text.primary }}>{usd(moneyOf(selTies))}</div>
              <div style={{ fontSize: 13, color: theme.text.secondary }}>{`Money in the selection's ties, ${winLabel}${multi ? ", each tie counted once" : ""}`}</div>
            </div>
            {multi ? sels.map((s: number, k: number) => <div key={s} style={{ minWidth: 150 }}><div style={{ fontSize: 17, lineHeight: "24px", fontWeight: 600, color: theme.text.primary }}>{usd(moneyOf(tiesOf(s)))}</div><div style={{ fontSize: 13, color: theme.text.secondary }}>{`${k + 1} · ${NODES[s].name}`}</div></div>) : null}
            <div style={{ flex: "1 1 260px", fontSize: 13, color: theme.text.secondary }}>{`${selTies.length} ties drawn${nBelow ? `, ${nBelow} of them below the confidence filter (dashed, faded)` : ""}. Money by confidence: high ${usd(confMoney[0])}, medium ${usd(confMoney[1])}, low ${usd(confMoney[2])}.${undatedMoney > 0 ? ` ${usd(undatedMoney)} in undated money ties (holdings) is left out of this window.` : ""}${hidWin ? ` ${hidWin} ties fall outside the window.` : ""}`}</div>
          </div>
        ) : null}
        {sels.length > 0 && selTies.length === 0 ? (
          <Callout lead="No ties to draw">{selAll.length === 0 ? `The map data has no ties for ${sels.length === 1 ? "this entity" : "these entities"} (an indexed entity without capped ties). The full totals are in the panel below.` : `${sels.length === 1 ? "This entity has" : "These entities have"} ${selAll.length} ties in the map data: ${hidWin} fall outside ${winLabel}, and the other ${selAll.length - hidWin} are hidden by the layer, tie-type, minimum-$ or party filters${lowSel ? "" : " or the confidence filter"}.`}</Callout>
        ) : null}
        {sels.length > 0 && selTies.length === 0 && selAll.length > 0 ? (
          <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
            {!allTime ? <Button label="Show all time" variant="primary" onClick={() => setPreset("all")} /> : null}
            <Button label="All families and types" onClick={() => { preset(null); setTyOn(TY.map(() => true)); setMinUsd("0"); }} />
            {!lowSel ? <Button label="Show lower-confidence ties" onClick={() => setLowSel(true)} /> : null}
          </div>
        ) : null}
