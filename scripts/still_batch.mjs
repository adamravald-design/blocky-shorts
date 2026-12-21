// Many stills fast: STILLS=<dir with bundle/ and <name>.json props> [DRAFT=0 for full size] node scripts/still_batch.mjs <name>:<frame> ...  -> <dir>/<name>/f<frame>.jpg
// (bundle first: npx remotion bundle src/index.ts --out-dir=<dir>/bundle). Drafts draw at half size; motion blur is off in every still.
import { openBrowser, selectComposition, renderStill } from "@remotion/renderer"; import fs from "fs";
const S = process.env.STILLS ?? "out/stills", draft = process.env.DRAFT !== "0", jobs = process.argv.slice(2).map((a) => a.split(":"));
const opts = { chromiumOptions: { gl: "swangle" }, timeoutInMilliseconds: 240000, logLevel: "error" };
const props = {}; const load = (v) => (props[v] ??= (() => { const d = JSON.parse(fs.readFileSync(`${S}/${v}.json`, "utf8")); d.scale = draft ? 0.5 : 1; for (const q of d.shots.shots) q.motionBlur = "off"; return d; })());
let k = 0;
await Promise.all([0, 1].map(async () => {
  const br = await openBrowser("chrome", { chromiumOptions: opts.chromiumOptions, logLevel: "error" });
  for (;;) { const j = jobs[k++]; if (!j) break; const [v, f] = j, t = Date.now(); fs.mkdirSync(`${S}/${v}`, { recursive: true });
    const inputProps = load(v), composition = await selectComposition({ serveUrl: `${S}/bundle`, id: "Final", inputProps, puppeteerInstance: br, ...opts }); const t1 = Date.now();
    await renderStill({ composition, serveUrl: `${S}/bundle`, output: `${S}/${v}/f${f}.jpg`, imageFormat: "jpeg", jpegQuality: 92, frame: +f, inputProps, scale: draft ? 0.5 : 1, puppeteerInstance: br, overwrite: true, ...opts });
    console.log(v, f, "select", t1 - t, "render", Date.now() - t1); }
  await br.close({ silent: true });
}));
