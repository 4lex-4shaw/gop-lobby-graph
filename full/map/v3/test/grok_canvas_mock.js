const React = require("react");
const h = React.createElement;
const box = (name) => (p) => h("div", { "data-k": name }, p.heading ? h("h3", null, p.heading) : null, p.caption ? h("i", null, p.caption) : null, p.label && name !== "Input" ? h("b", null, `[${name}:${p.label}${p.value !== undefined ? "=" + String(p.value) : ""}]`) : null, p.lead ? h("b", null, p.lead) : null,
  p.rows ? h("table", null, p.rows.map((r, i) => h("tr", { key: i }, Array.isArray(r) ? r.map((c, j) => h("td", { key: j }, c)) : h("td", null, r.title || "")))) : null, p.children);
const names = ["Page","Section","Text","Callout","Metrics","Table","Grid","Bars","ColumnSeries","Rows","Properties","Segmented","Select","Toggle","Input","Button","TableOfContents"];
const T = { bg: { base: "#fff", subtle: "#eee", elevated: "#fff" }, text: { primary: "#000", secondary: "#555", tertiary: "#888" }, border: { subtle: "#eee", default: "#ddd", strong: "#aaa", weak: "#eee" }, font: { family: "sans", label: {} }, dataviz: { categorical: ["#00f","#ff0","#0ff"], other: "#999", negative: "#f00" } };
module.exports = Object.fromEntries(names.map((n) => [n, box(n)]));
Object.assign(module.exports, { useGrokTheme: () => T, useState: React.useState, useRef: React.useRef, useEffect: React.useEffect });
