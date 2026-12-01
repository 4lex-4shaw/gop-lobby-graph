        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 16px" }}>
          <span style={{ color: theme.text.secondary, fontSize: 13 }}>People, filled by party:</span>
          {swatch(PARTY_COL.R, "Republican", "c")}{swatch(PARTY_COL.D, "Democrat", "c")}{swatch(PARTY_COL.I, "Independent", "c")}{swatch(PARTY_COL.M, "Mixed lean", "c")}{swatch(PARTY_COL.U, "Unknown lean", "c")}
          {swatch(theme.text.tertiary, "Lobbyist", "c")}{swatch(theme.text.tertiary, "Member", "s")}
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: "6px 20px" }}>
          <span style={{ color: theme.text.secondary, fontSize: 13 }}>Each layer family has one colour for its ties and its entities:</span>
          {LEG.map((g: [number, [string, string][]]) => <span key={g[0]} style={{ display: "inline-flex", alignItems: "center", gap: 6, flexWrap: "wrap" }}>{swatch(FAM_COL[g[0]], `${FAM[g[0]]}${g[1].length ? "" : " (ties only)"}`, "l")}{g[1].map((x: [string, string]) => swatch(FAM_COL[g[0]], x[1], x[0]))}</span>)}
        </div>
