// node blender/people.cjs <cast.json> <outdir>      every person once (GLB, part by part) and all the face pictures
const http = require("http"), fs = require("fs"), path = require("path"), { execSync } = require("child_process"), { chromium } = require("playwright");
const [, , cf, D] = process.argv, root = path.join(__dirname, ".."), page = fs.mkdtempSync(path.join(require("os").tmpdir(), "people-")); fs.mkdirSync(D, { recursive: true });
execSync(`npx esbuild blender/people.ts --bundle --outfile=${page}/b.js --loader:.json=json --log-level=error`, { cwd: root, stdio: "inherit" });
fs.copyFileSync(root + "/public/skies/cumulus.webp", page + "/cumulus.webp"); fs.writeFileSync(page + "/index.html", '<script src="/b.js"></script>');
(async () => {
  const srv = http.createServer((q, r) => {
    if (q.url.startsWith("/save?")) { const w = fs.createWriteStream(path.join(D, decodeURIComponent(q.url.slice(6)).replace(/[^\w.]/g, ""))); q.pipe(w); w.on("finish", () => r.end("ok")); return; }
    const f = page + (q.url === "/" ? "/index.html" : path.normalize(q.url)); if (!fs.existsSync(f)) { r.statusCode = 404; return r.end(); }
    r.setHeader("content-type", f.endsWith("html") ? "text/html" : f.endsWith("js") ? "text/javascript" : "image/webp"); fs.createReadStream(f).pipe(r); });
  await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
  const br = await chromium.launch({ args: ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] }), p = await br.newPage(); p.setDefaultTimeout(0); p.on("pageerror", (e) => console.log("ERR", e.message)); p.on("console", (m) => console.log(m.text()));
  await p.goto(`http://127.0.0.1:${srv.address().port}/`); console.log(await p.evaluate(([c, f]) => people(c, f), [JSON.parse(fs.readFileSync(cf)), JSON.parse(fs.readFileSync(__dirname + "/faces.json"))]));
  await br.close(); srv.close();
})();
