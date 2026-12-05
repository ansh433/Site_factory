// Opus-only render check for web/ without npm install (uses preinstalled react, react-dom, tailwindcss, esbuild).
// Usage (from any dir): node tools/verify_web.mjs <slug>...   → out/<slug>/index.html in the current dir
import * as esbuild from "/opt/npm-tools/node_modules/esbuild/lib/main.js";
import fs from "fs"; import path from "path";
const WEB = "/home/claude/site_factory/web";
await esbuild.build({
  entryPoints: [path.join(path.dirname(new URL(import.meta.url).pathname),"verify_stubs/entry.jsx")], bundle: true, platform: "node", format: "esm", outfile: "out/render.mjs", banner: { js: "import { createRequire } from \"module\"; const require = createRequire(import.meta.url);" },
  jsx: "automatic", nodePaths: ["/opt/npm-tools/node_modules"], logLevel: "warning",
  alias: { "motion/react": path.join(path.dirname(new URL(import.meta.url).pathname),"verify_stubs/motion.jsx"), "next/image": path.join(path.dirname(new URL(import.meta.url).pathname),"verify_stubs/image.jsx"), "@": WEB + "/src" },
  loader: { ".json": "json" },
});
const { render } = await import(path.resolve("out/render.mjs") + "?" + Date.now());
// Tailwind v4 compile
const { compile } = await import("/opt/npm-tools/node_modules/tailwindcss/dist/lib.mjs");
const css = fs.readFileSync(WEB + "/src/app/globals.css", "utf8");
const loadStylesheet = async (id, base) => {
  const p = id === "tailwindcss" ? "/opt/npm-tools/node_modules/tailwindcss/index.css" : path.resolve(base, id);
  return { path: p, base: path.dirname(p), content: fs.readFileSync(p, "utf8") };
};
const c = await compile(css, { base: WEB + "/src/app", loadStylesheet });
const files = []; const walk = d => fs.readdirSync(d,{withFileTypes:true}).forEach(e => e.isDirectory()? walk(d+"/"+e.name) : /\.(tsx|ts)$/.test(e.name) && files.push(d+"/"+e.name)); walk(WEB+"/src");
const cand = new Set(); for (const f of files) for (const m of fs.readFileSync(f,"utf8").matchAll(/[^\s"'`{}<>]+/g)) cand.add(m[0]);
const outCss = c.build([...cand]);
const fonts = `<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,300..600&family=Manrope:wght@400;500;600;700&display=swap"><style>html{--font-fraunces:'Fraunces';--font-manrope:'Manrope'}</style>`;
for (const slug of process.argv.slice(2)) {
  const html = `<!DOCTYPE html><html lang="en" data-tokens="dawn-ridge"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">${fonts}<style>${outCss}</style></head><body>${render(slug)}</body></html>`;
  fs.mkdirSync("out/"+slug, {recursive:true});
  fs.writeFileSync(`out/${slug}/index.html`, html.replaceAll('/img/', WEB + '/public/img/'));
  console.log("rendered", slug, html.length, "css", outCss.length);
}
