import { createRoot } from "react-dom/client";
import { createElement } from "react";
// @ts-ignore
import App from "./page.tsx";
window.addEventListener("error", (e) => { (window as any).__errs = ((window as any).__errs || []).concat(String(e.message)); });
const t0 = performance.now();
createRoot(document.getElementById("root")!).render(createElement(App));
(window as any).__t0 = t0;
