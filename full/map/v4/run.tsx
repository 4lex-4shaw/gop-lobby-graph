import { renderToString } from "react-dom/server";
import { createElement } from "react";
// @ts-ignore
import App from "./page.tsx";
const html = renderToString(createElement(App));
console.log(html.length);
require("fs").writeFileSync(process.env.OUT || "out.html", html);
