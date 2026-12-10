import * as esbuild from "esbuild";
import { copyFileSync, mkdirSync, writeFileSync } from "fs";
import path from "path";
import { fileURLToPath } from "url";

const dir = path.dirname(fileURLToPath(import.meta.url));
mkdirSync("dist", { recursive: true });

await esbuild.build({
  absWorkingDir: dir,
  entryPoints: ["main.tsx"],
  outfile: "dist/bundle.js",
  bundle: true,
  format: "iife",
  target: ["es2020"],
  jsx: "automatic",
  alias: { "grok/canvas": path.join(dir, "canvas-shim.js") },
  nodePaths: [path.join(dir, "node_modules")],
  define: { "process.env.NODE_ENV": '"production"' },
  minify: true,
  legalComments: "none",
  logLevel: "info",
});

copyFileSync("index.html", "dist/index.html");
copyFileSync("styles.css", "dist/styles.css");
copyFileSync("favicon.svg", "dist/favicon.svg");
writeFileSync("dist/.nojekyll", "");
