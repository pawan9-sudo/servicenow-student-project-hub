// Renders each project's banner and Mermaid diagrams to PNG with headless Chrome.
// Usage: CHROME=/path/to/chrome node scripts/render_readme_images.mjs
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), "..");
const chrome = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const catalog = JSON.parse(fs.readFileSync(path.join(root, "website/assets/projects.js"), "utf8").replace(/^window.HUB_PROJECTS = /, "").replace(/;\s*$/, ""));
const proc = spawn(chrome, ["--headless=new", "--remote-debugging-port=9334", "--user-data-dir=" + fs.mkdtempSync(path.join(os.tmpdir(), "rd-")), "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let tabs;
for (let i = 0; i < 60 && !tabs; i++) { try { tabs = await (await fetch("http://127.0.0.1:9334/json")).json(); } catch { await sleep(250); } }
const ws = new WebSocket(tabs.find((t) => t.type === "page").webSocketDebuggerUrl);
await new Promise((r) => (ws.onopen = r));
let id = 0; const pend = {};
ws.onmessage = (e) => { const m = JSON.parse(e.data); if (m.id) { pend[m.id](m.result); delete pend[m.id]; } };
const send = (method, params = {}) => new Promise((r) => { pend[++id] = r; ws.send(JSON.stringify({ id, method, params })); });
const ev = async (expression) => {
  const r = await send("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true });
  if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails));
  return r.result.value;
};
const shot = async (file) => {
  const [width, height] = await ev("(()=>{const b=document.getElementById('c').getBoundingClientRect();return [Math.ceil(b.width),Math.ceil(b.height)]})()");
  const r = await send("Page.captureScreenshot", { clip: { x: 0, y: 0, width, height, scale: 1 }, captureBeyondViewport: true });
  fs.writeFileSync(file, Buffer.from(r.data, "base64"));
};
await send("Emulation.setDeviceMetricsOverride", { width: 1400, height: 1000, deviceScaleFactor: 1.5, mobile: false });
await send("Page.navigate", { url: "https://example.com" });
await sleep(2500);
await ev(`(async()=>{document.documentElement.innerHTML='<head></head><body><div id="c"></div></body>';document.documentElement.removeAttribute('style');document.body.style.cssText='margin:0;background:#fff;font-family:Helvetica,Arial,sans-serif;width:auto';
await new Promise((ok,no)=>{const s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js';s.onload=ok;s.onerror=no;document.head.appendChild(s)});
mermaid.initialize({startOnLoad:false,theme:'base',flowchart:{useMaxWidth:false},sequence:{useMaxWidth:false,mirrorActors:false},er:{useMaxWidth:false,fontSize:14},
themeVariables:{fontFamily:'Helvetica, Arial, sans-serif',primaryColor:'#eef3fa',primaryTextColor:'#0b1f3a',primaryBorderColor:'#1c3d66',lineColor:'#c45f12',secondaryColor:'#fff4ea',tertiaryColor:'#ffffff',actorBkg:'#eef3fa',actorBorder:'#1c3d66',actorTextColor:'#0b1f3a',signalColor:'#c45f12',signalTextColor:'#0b1f3a',edgeLabelBackground:'#ffffff'}});})()`);
let n = 0;
for (const p of catalog) {
  const dir = path.join(root, "projects", "project-" + p.slot);
  const out = path.join(dir, "images");
  fs.mkdirSync(out, { recursive: true });
  const banner = `<div style="color:#ffb27a;font-weight:700;letter-spacing:2px;font-size:16px">SERVICENOW PROJECT ${p.slot} · ${p.category.toUpperCase()}</div>
<div style="color:#fff;font-size:40px;font-weight:700;margin:14px 0 22px;line-height:1.15">${p.title}</div>
<div>${p.skills.map((s) => `<span style="display:inline-block;border:1px solid #e87722;color:#fff;border-radius:20px;padding:6px 14px;margin:0 8px 8px 0;font-size:15px">${s}</span>`).join("")}</div>`;
  await ev(`(()=>{const c=document.getElementById('c');c.style.cssText='box-sizing:border-box;width:1100px;padding:44px 52px;background:linear-gradient(120deg,#0b1f3a,#1c3d66);border-bottom:8px solid #e87722';c.innerHTML=${JSON.stringify(banner)}})()`);
  await shot(path.join(out, "banner.png"));
  for (const f of fs.readdirSync(path.join(dir, "diagrams")).filter((f) => f.endsWith(".mmd"))) {
    const src = fs.readFileSync(path.join(dir, "diagrams", f), "utf8");
    await ev(`(async()=>{const c=document.getElementById('c');c.style.cssText='display:inline-block;padding:28px;background:#fff';const r=await mermaid.render('d${++n}',${JSON.stringify(src)});c.innerHTML=r.svg;c.querySelector('svg').style.display='block'})()`);
    await shot(path.join(out, f.replace(".mmd", ".png")));
  }
}
console.log("Rendered", n, "diagrams");
proc.kill(); process.exit(0);
