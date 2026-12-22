// usage: node scripts/bridge-stills.mjs <outPrefix> <frame,frame,...> [scale]  (bundles once, GPU via ANGLE, jpeg)
// SHORT_ENTRY=src/sandboxes/<name>/index.tsx renders a sandbox copy instead of the main project entry.
// Env: SHORT_ENTRY (alias BRIDGE_ENTRY), SHORT_COMP (alias BRIDGE_COMP, default BridgeShort),
//      SHORT_TMP (alias REMOTION_TMP, big-drive temp folder), CHROME_EXECUTABLE (optional browser override).
import fs from "node:fs";
import path from "node:path";

const [prefix, frames, scale = "0.5"] = process.argv.slice(2);
if (!prefix || !frames) {
  console.error("usage: node scripts/bridge-stills.mjs <outPrefix> <frame,frame,...> [scale]");
  process.exit(2);
}
// Remotion bundles fill the temp folder (~1.3 GB each): set SHORT_TMP to a folder on a big drive
const tmp = process.env.SHORT_TMP || process.env.REMOTION_TMP;
if (tmp) { fs.mkdirSync(tmp, { recursive: true }); process.env.TEMP = process.env.TMP = tmp; }

const { bundle } = await import("@remotion/bundler");
const { renderStill, selectComposition } = await import("@remotion/renderer");

// Browser: prefer an explicit override, then a short list of common install paths, else let Remotion detect.
const candidates = [
  process.env.CHROME_EXECUTABLE,
  "C:/Program Files/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
  "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
].filter(Boolean);
const browserExecutable = candidates.find((p) => fs.existsSync(p));
const chromiumOptions = { gl: "angle" };
const entryPoint = process.env.SHORT_ENTRY || process.env.BRIDGE_ENTRY || "src/index.ts";
const compId = process.env.SHORT_COMP || process.env.BRIDGE_COMP || "BridgeShort";
const serveUrl = await bundle({ entryPoint: path.resolve(entryPoint), publicDir: path.resolve("public") });
const composition = await selectComposition({ serveUrl, id: compId, ...(browserExecutable ? { browserExecutable } : {}), chromiumOptions });
const onBrowserLog = (l) => { if (l.type === "error" || l.type === "warning") console.log(`[${l.type}]`, l.text.slice(0, 300)); };
for (const f of frames.split(",").map(Number)) {
  const t0 = Date.now();
  const outPath = `${prefix}${f}.jpg`;
  fs.mkdirSync(path.dirname(outPath) || ".", { recursive: true });
  await renderStill({ composition, serveUrl, frame: f, output: outPath, imageFormat: "jpeg", jpegQuality: 88, scale: Number(scale),
    ...(browserExecutable ? { browserExecutable } : {}), chromiumOptions, timeoutInMilliseconds: 180000, onBrowserLog });
  console.log("still", f, ((Date.now() - t0) / 1000).toFixed(1) + "s");
}
