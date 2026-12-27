// node blender/bake.cjs <props.json (as final.json)> <outdir> <from> <to>   (frames of that file; about 0.3 s each)
const http = require("http"), fs = require("fs"), path = require("path"), { execSync } = require("child_process"), { chromium } = require("playwright");
const [, , pf, D, a, b] = process.argv, root = path.join(__dirname, ".."), page = fs.mkdtempSync(path.join(require("os").tmpdir(), "bake-")); fs.mkdirSync(D, { recursive: true });
execSync(`npx esbuild blender/bake.ts --bundle --outfile=${page}/b.js --loader:.json=json --log-level=error`, { cwd: root, stdio: "inherit" });
fs.copyFileSync(root + "/public/skies/cumulus.webp", page + "/cumulus.webp"); fs.writeFileSync(page + "/index.html", '<script src="/b.js"></script>');
(async () => {
  const srv = http.createServer((q, r) => {
    if (q.url.startsWith("/save?")) { const w = fs.createWriteStream(path.join(D, q.url.slice(6).replace(/[^\w.]/g, ""))); q.pipe(w); w.on("finish", () => r.end("ok")); return; }
    const f = page + (q.url === "/" ? "/index.html" : path.normalize(q.url)); if (!fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
    r.setHeader("content-type", f.endsWith("html") ? "text/html" : "text/javascript"); fs.createReadStream(f).pipe(r); });
  await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
  const br = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] }), p = await br.newPage(); p.setDefaultTimeout(0); p.on("pageerror", (e) => console.log("ERR", e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/`); const i = await p.evaluate(([x, f]) => bake(x, f), [JSON.parse(fs.readFileSync(pf)).shots, Array.from({ length: b - a + 1 }, (_, k) => +a + k)]);
  fs.writeFileSync(path.join(D, "info.json"), JSON.stringify(i)); console.log(i.frames.length, "frames,", i.meshes.length, "meshes baked"); await br.close(); srv.close();
})();
