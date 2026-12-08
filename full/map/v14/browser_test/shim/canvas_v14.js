const React = require("react");
const h = React.createElement;
const T = { bg: { base: "#fff", subtle: "#f4f4f4", elevated: "#fff" }, text: { primary: "#111", secondary: "#555", tertiary: "#888" }, border: { subtle: "#eee", default: "#ddd", strong: "#aaa", weak: "#eee" }, fill: { hover: "#0001" }, font: { family: "sans-serif", label: {}, metric: { fontSize: "24px", lineHeight: "30px" } }, dataviz: { categorical: ["#3b82f6","#ef4444","#10b981","#f59e0b","#8b5cf6","#ec4899","#14b8a6","#f97316"], other: "#999", negative: "#f00", positive: "#0a0" }, accent: { primary: "#3b82f6" } };
const box = (name) => (p) => h("div", { "data-k": name }, p.title ? h("h2", null, p.title) : null, p.heading ? h("h3", null, p.heading) : null, p.caption ? h("i", null, p.caption) : null, p.lead ? h("b", null, p.lead) : null,
  p.items ? h("ul", null, p.items.map((t, i) => h("li", { key: i }, typeof t === "string" ? t : (t.value !== undefined ? (t.label || "") + ": " + (typeof t.value === "string" ? t.value : "") : (t.text || t.label || ""))))) : null,
  p.rows ? h("table", null, h("tbody", null, p.rows.map((r, i) => h("tr", { key: i }, Array.isArray(r) ? r.map((c, j) => h("td", { key: j }, c && typeof c === "object" && !React.isValidElement(c) ? (c.text ?? c.label ?? "") : c)) : h("td", null, r.title || r.label || ""))))) : null, p.children);
const names = ["Page","Section","Text","Callout","Metrics","Table","Grid","Bars","ColumnSeries","Rows","Properties","TableOfContents","BulletList"];
module.exports = Object.fromEntries(names.map((n) => [n, box(n)]));
const optv = (o) => typeof o === "string" ? o : o.value;
const optl = (o) => typeof o === "string" ? o : o.label;
module.exports.Select = (p) => h("label", { "data-k": "Select" }, p.label || "", h("select", { "data-label": p.label || "", value: p.value, onChange: (e) => p.onChange && p.onChange(e.target.value) }, (p.options || []).map((o, i) => h("option", { key: i, value: optv(o) }, optl(o)))));
module.exports.Segmented = (p) => h("div", { "data-k": "Segmented" }, (p.options || []).map((o, i) => h("button", { key: i, "data-v": optv(o), "aria-pressed": optv(o) === p.value, onClick: () => p.onChange && p.onChange(optv(o)) }, optl(o))));
module.exports.Toggle = (p) => h("label", { "data-k": "Toggle" }, h("input", { type: "checkbox", "data-label": p.label || "", checked: !!(p.checked ?? p.value), onChange: (e) => (p.onChange || p.onCheckedChange) && (p.onChange || p.onCheckedChange)(e.target.checked) }), p.label || "");
module.exports.Input = (p) => h("input", { "data-k": "Input", placeholder: p.placeholder || p.label || "", value: p.value, onChange: (e) => p.onChange && p.onChange(e.target.value), onKeyDown: p.onKeyDown });
module.exports.Button = (p) => h("button", { "data-k": "Button", onClick: p.onClick, disabled: p.disabled }, p.children || p.label);
Object.assign(module.exports, { useGrokTheme: () => T, useState: React.useState, useRef: React.useRef, useEffect: React.useEffect, useMemo: React.useMemo });
