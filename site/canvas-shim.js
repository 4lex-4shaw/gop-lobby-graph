import React from "react";

const h = React.createElement;

const theme = {
  bg: { base: "#fff", subtle: "#f4f4f5", elevated: "#fff" },
  text: { primary: "#18181b", secondary: "#3f3f46", tertiary: "#71717a" },
  border: { subtle: "#e4e4e7", default: "#d4d4d8", strong: "#a1a1aa", weak: "#e4e4e7" },
  fill: { hover: "#0000000d" },
  font: { family: "system-ui, sans-serif", label: {}, metric: { fontSize: "28px", lineHeight: "34px" } },
  dataviz: { categorical: ["#b91c1c", "#1d4ed8", "#71717a", "#b45309", "#047857", "#7c3aed", "#0f766e", "#c2410c"], other: "#71717a", negative: "#b91c1c", positive: "#047857" },
  accent: { primary: "#1d4ed8" },
};

const optv = (o) => (typeof o === "string" ? o : o.value);
const optl = (o) => (typeof o === "string" ? o : o.label);

function cell(c, key) {
  if (c == null || c === false) return h("td", { key });
  if (React.isValidElement(c)) return h("td", { key }, c);
  if (typeof c === "object") {
    const tone = c.tone === "success" ? "tone-ok" : c.tone === "warning" ? "tone-warn" : c.tone === "danger" ? "tone-bad" : "";
    return h("td", { key, className: tone }, c.text ?? c.label ?? "");
  }
  return h("td", { key }, c);
}

function linkify(text, key) {
  const s = String(text);
  const m = s.match(/https?:\/\/[^\s)]+/);
  if (!m) return h("li", { key }, s);
  const i = s.indexOf(m[0]);
  return h("li", { key }, s.slice(0, i), h("a", { href: m[0], rel: "noreferrer" }, m[0]), s.slice(i + m[0].length));
}

export function Page(p) {
  return h("article", { className: "page", "data-k": "Page" },
    h("header", { className: "page-head" },
      h("h1", null, p.title),
      p.summary ? h("p", { className: "summary" }, p.summary) : null,
      p.sources && p.sources.length ? h("details", { className: "sources" }, h("summary", null, "Sources"), h("ul", null, p.sources.map(linkify))) : null,
    ),
    p.children);
}

export function Section(p) {
  return h("section", { className: "section", id: p.id, "data-k": "Section" },
    p.heading ? h("h2", null, p.heading) : null,
    p.caption ? h("p", { className: "caption" }, p.caption) : null,
    p.children);
}

export function Text(p) {
  return h("p", { className: "text", "data-k": "Text" }, p.children);
}

export function Callout(p) {
  return h("aside", { className: "callout", "data-k": "Callout" },
    p.lead ? h("strong", null, p.lead) : null,
    p.lead ? " " : null,
    p.children);
}

export function Metrics(p) {
  const items = p.metrics || [];
  return h("div", { className: "metrics", "data-k": "Metrics" },
    items.map((m, i) => h("div", { key: i, className: "metric" },
      h("div", { className: "metric-value" }, m.value),
      h("div", { className: "metric-label" }, m.label),
      m.detail ? h("div", { className: "metric-detail" }, m.detail) : null)));
}

export function Table(p) {
  const columns = p.columns || [];
  const align = p.align || [];
  const rows = p.rows || [];
  return h("div", { className: "table-wrap", "data-k": "Table" },
    h("table", null,
      columns.length ? h("thead", null, h("tr", null, columns.map((c, i) => h("th", { key: i, style: { textAlign: align[i] || "start" } }, c)))) : null,
      h("tbody", null, rows.map((r, i) => h("tr", { key: i },
        Array.isArray(r)
          ? r.map((c, j) => {
            const td = cell(c, j);
            const a = align[j];
            return a ? React.cloneElement(td, { style: { textAlign: a } }) : td;
          })
          : h("td", null, r && (r.title || r.label || "")))))));
}

export function Grid(p) {
  const n = Number(p.columns) || 2;
  return h("div", { className: "grid", "data-k": "Grid", style: { gridTemplateColumns: `repeat(${n}, minmax(0, 1fr))` } }, p.children);
}

export function Bars(p) {
  const bars = p.bars || [];
  const max = Math.max(1, ...bars.map((b) => Number(b.value) || 0));
  return h("div", { className: "bars", "data-k": "Bars" },
    bars.map((b, i) => h("div", { key: i, className: "bar-row" },
      h("div", { className: "bar-label" }, b.label),
      h("div", { className: "bar-track" }, h("div", { className: "bar-fill", style: { width: `${(100 * (Number(b.value) || 0)) / max}%` } })),
      h("div", { className: "bar-value" }, b.display || String(b.value)),
      b.meta ? h("div", { className: "bar-meta" }, b.meta) : null)));
}

export function ColumnSeries(p) {
  const labels = p.labels || [];
  const series = p.series || [];
  const fmt = typeof p.format === "function" ? p.format : (v) => String(v);
  const max = Math.max(1, ...series.flatMap((s) => s.values || []));
  const colors = theme.dataviz.categorical;
  return h("div", { "data-k": "ColumnSeries" },
    h("div", { className: "legend-row" }, series.map((s, i) => h("span", { key: i, className: "legend-item" },
      h("i", { style: { background: colors[i % colors.length] } }), s.name))),
    h("div", { className: "cols" }, labels.map((label, i) => h("div", { key: i, className: "col" },
      h("div", { className: "col-bars" }, series.map((s, j) => {
        const v = (s.values && s.values[i]) || 0;
        return h("div", { key: j, className: "col-bar", title: `${s.name}: ${fmt(v)}`, style: { height: `${(100 * v) / max}%`, background: colors[j % colors.length] } });
      })),
      h("div", { className: "col-label" }, label)))));
}

export function Rows(p) {
  const rows = p.rows || [];
  return h("div", { className: "rows", "data-k": "Rows" },
    rows.map((r, i) => h("div", { key: i, className: "row-card" },
      r.lead ? h("div", { className: "row-lead" }, r.lead) : null,
      r.title ? h("div", { className: "row-title" }, r.title) : null,
      r.detail ? h("div", { className: "row-detail" }, r.detail) : null)));
}

export function Properties(p) {
  const items = p.items || [];
  return h("dl", { className: "props", "data-k": "Properties" },
    items.map((t, i) => h("div", { key: i },
      h("dt", null, t.label),
      h("dd", null, React.isValidElement(t.value) || typeof t.value === "string" || typeof t.value === "number" ? t.value : t.value == null ? "" : String(t.value)))));
}

export function TableOfContents(p) {
  const items = p.items || [];
  return h("nav", { className: "toc", "data-k": "TableOfContents" },
    h("ul", null, items.map((t, i) => h("li", { key: i }, h("a", { href: `#${t.id}` }, t.label || t.text || "")))));
}

export function BulletList(p) {
  const items = p.items || [];
  return h("ul", { className: "bullets", "data-k": "BulletList" },
    items.map((t, i) => h("li", { key: i }, typeof t === "string" ? t : (t.text || t.label || ""))));
}

export function Select(p) {
  return h("label", { className: "field", "data-k": "Select" },
    p.label ? h("span", null, p.label) : null,
    h("select", { "data-label": p.label || "", value: p.value, onChange: (e) => p.onChange && p.onChange(e.target.value) },
      (p.options || []).map((o, i) => h("option", { key: i, value: optv(o) }, optl(o)))));
}

export function Segmented(p) {
  return h("div", { className: "segmented", "data-k": "Segmented", role: "group" },
    (p.options || []).map((o, i) => h("button", {
      key: i,
      type: "button",
      "data-v": optv(o),
      "aria-pressed": optv(o) === p.value,
      onClick: () => p.onChange && p.onChange(optv(o)),
    }, optl(o))));
}

export function Toggle(p) {
  const checked = !!(p.checked ?? p.value);
  return h("label", { className: "toggle", "data-k": "Toggle" },
    h("input", {
      type: "checkbox",
      "data-label": p.label || "",
      checked,
      onChange: (e) => (p.onChange || p.onCheckedChange) && (p.onChange || p.onCheckedChange)(e.target.checked),
    }),
    h("span", null, p.label || ""));
}

export function Input(p) {
  return h("label", { className: "field", "data-k": "Input" },
    p.label ? h("span", null, p.label) : null,
    h("input", {
      type: p.type || "text",
      placeholder: p.placeholder || "",
      value: p.value,
      onChange: (e) => p.onChange && p.onChange(e.target.value),
      onKeyDown: p.onKeyDown,
    }));
}

export function Button(p) {
  return h("button", {
    type: "button",
    className: p.variant === "primary" ? "btn primary" : "btn",
    "data-k": "Button",
    onClick: p.onClick,
    disabled: p.disabled,
  }, p.children || p.label);
}

export function useGrokTheme() { return theme; }
export const useState = React.useState;
export const useRef = React.useRef;
export const useEffect = React.useEffect;
export const useMemo = React.useMemo;
