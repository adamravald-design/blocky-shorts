// "landscape" (owner 2026-12-20: "when falling the arena is too small ... make it look like the character is falling into an actual world"):
// the whole world around the set, seen from the sky-dive: a town of streets, houses and lights, a river with bridges, fields, forests,
// hills and mountains, out to ~900 studs. Everything is instanced (a handful of draw calls for thousands of pieces) so the sky-dive
// shot renders about as fast as before. Themes give every video its own world (THEMES below). Static: a pure function of nothing.
// { type: "landscape", centre: [x, z] (landing spot), keep: 45 (radius left free for the real set), town: 260 (town radius),
//   theme: "japan" | "desert" | "snow" | "beach" | "city" | "farm" | "jungle" | "han" | "byz", night: false, seed, show: [f0, f1],
//   sea: dz (optional: everything beyond centre z + dz, toward -z, is open sea with boats; a sand strip along the coast; seaY: its height, default 0.07) }
import * as THREE from "three";
import { finish } from "../looks/finish";
import { vfx } from "./index";
import { rng } from "../core/rng";

type Theme = { ground: string; fields: string[]; roofs: string[]; walls: string; street: string; trees: string[]; hills: string[];
               water: string; light: string; treeShape: "ball" | "cone" | "palm"; snowCaps?: boolean; block: number; houseH: [number, number] };
const THEMES: Record<string, Theme> = {
  japan:  { ground: "#5e6e44", fields: ["#6e8a48", "#7f9a52", "#5a7a40", "#8a9a5a", "#4e6e4a", "#9aa868"], roofs: ["#545660", "#4a4c56", "#b8503a", "#5e6068", "#3e4048"],
            walls: "#efe4cc", street: "#8a8070", trees: ["#3e5e2e", "#4a6a34", "#c8502a", "#d8742a", "#2e4e2a"], hills: ["#4e6a3e", "#5a7448", "#46603a"], water: "#3a6a8a",
            light: "#ffc070", treeShape: "ball", block: 26, houseH: [4, 7] },
  desert: { ground: "#c89c64", fields: ["#c09060", "#d4aa72", "#b88a58", "#8a9a50", "#6a8a3a", "#d8b47c"], roofs: ["#f0e6d4", "#c86a3a", "#e8dcc4", "#3a7ab8", "#d8c4a0"],
            walls: "#f0dcb8", street: "#8a6a48", trees: ["#5a8a34", "#6a9a3a"], hills: ["#c8945a", "#d8a86a", "#b8804a"], water: "#2a8aa8", light: "#ffc880",
            treeShape: "palm", block: 22, houseH: [3, 6] },
  snow:   { ground: "#dfe6ee", fields: ["#eef2f6", "#d0dae4", "#c4ced8", "#e6ecf2", "#b8c4d0"], roofs: ["#f4f8fc", "#8a4a3a", "#5a5a66", "#a83a2a", "#f0f4f8"],
            walls: "#a8785a", street: "#6e7680", trees: ["#2e4a3a", "#3a5644", "#26402e"], hills: ["#dfe8f0", "#cdd8e2", "#e8eef4"], water: "#3a6a8a",
            light: "#ffd090", treeShape: "cone", snowCaps: true, block: 24, houseH: [4, 7] },
  beach:  { ground: "#e8d6a6", fields: ["#7aa84a", "#8ab854", "#e0cc98", "#6a983e"], roofs: ["#d8603a", "#e8e0d0", "#3a8ab8", "#f0c040"], walls: "#f4ece0",
            street: "#c8b890", trees: ["#4a8a3a", "#5a9a42"], hills: ["#6a9a48", "#7aa852"], water: "#2a9ac8", light: "#ffd080", treeShape: "palm", block: 22, houseH: [3, 6] },
  city:   { ground: "#6a6c70", fields: ["#5a7a48", "#6a8a52", "#7a7c80"], roofs: ["#8a8c94", "#6a6c74", "#a8aab0", "#4a4c54", "#b0a898"], walls: "#9a9ca4",
            street: "#3a3c42", trees: ["#4a6a3a", "#3e5e32"], hills: ["#5a7448", "#4e6a3e"], water: "#3a5a7a", light: "#ffe0a0", treeShape: "ball", block: 34, houseH: [10, 40] },
  farm:   { ground: "#6e8a48", fields: ["#d8c070", "#8aa852", "#a8b85a", "#c8a85a", "#6a8a40", "#e0d088"], roofs: ["#a83a2a", "#8a5a3a", "#5a5a5a"], walls: "#e8dcc8",
            street: "#a8906a", trees: ["#3e6a2e", "#4a7a34"], hills: ["#5a7a40", "#6a8a48"], water: "#4a7a9a", light: "#ffc070", treeShape: "ball", block: 40, houseH: [4, 7] },
  byz:    { ground: "#8a8468", fields: ["#8a9a52", "#a8a464", "#6e8446", "#b8a870", "#7a8a4a"], roofs: ["#b8603a", "#a8502e", "#c87048", "#8a4a2e", "#9aa0a8"],
            walls: "#e0d4bc", street: "#9a907a", trees: ["#2e4a30", "#34523a", "#4a6438"], hills: ["#6a7a4a", "#7a8452", "#5e6e44"], water: "#14284a",
            light: "#ffb860", treeShape: "cone", block: 24, houseH: [5, 9] },   // Byzantine Constantinople: pale stone, terracotta roofs, cypress, a dark sea at night
  abbey:  { ground: "#5f8040", fields: ["#6e9148", "#84a454", "#5a7a3c", "#c9b464", "#94a858", "#d6c47c", "#7c6a48"], roofs: ["#b8955a", "#a07c48", "#c4a468", "#8a6a40"],
            walls: "#e8dcc0", street: "#a08a64", trees: ["#3a6430", "#4a7638", "#5c883e", "#2f5428"], hills: ["#587c40", "#6a8e4a", "#4c7038"], water: "#4f8aa8",
            light: "#ffc070", treeShape: "ball", block: 44, houseH: [3.5, 5.5] },   // green medieval England: hedged fields, thatched cottages, oak woods
  han:    { ground: "#a8905e", fields: ["#c8b06a", "#b89a58", "#8a9a4e", "#d4bc78", "#7a8a44", "#c4a464"], roofs: ["#4a4c54", "#3e4048", "#5a5c64", "#8a3a2a"],
            walls: "#c8a878", street: "#9a8460", trees: ["#3e5a34", "#4a6438", "#56703e"], hills: ["#8a7a52", "#9a865a", "#7a6e4a"], water: "#8a7a4e",
            light: "#ffc070", treeShape: "ball", block: 28, houseH: [4, 6] },   // Han-dynasty loess country: millet, rammed earth, grey tile, a yellow river
  jungle: { ground: "#3e6a2e", fields: ["#4a7a34", "#3a6a2a", "#5a8a3a", "#2e5a26"], roofs: ["#8a6a3a", "#a8844a", "#6a5a3a"], walls: "#a8845a",
            street: "#8a6a48", trees: ["#2e6a2a", "#3a7a30", "#26582a", "#4a8a3a"], hills: ["#2e5a28", "#3a6a30"], water: "#3a7a6a", light: "#ffc070", treeShape: "ball", block: 22, houseH: [3, 5] },
};

vfx.add("landscape", (p, seed) => {
  const th = THEMES[p.theme ?? "japan"] ?? THEMES.japan, night = !!p.night, r = rng((p.seed ?? seed) * 31 + 7);
  const [cx, cz]: [number, number] = p.centre ?? [0, 0], keep = p.keep ?? 45, town = p.town ?? 260, far = p.far ?? 900;
  const g = new THREE.Group();
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3();
  const dim = night ? 0.8 : 1;
  const col = (hex: string, k = 1) => new THREE.Color(hex).multiplyScalar(k * dim);
  const pick2 = <T,>(a: T[], q: () => number) => a[Math.floor(q() * a.length)];
  const pick = <T,>(a: T[]) => a[Math.floor(r() * a.length)];
  const seaZ = p.sea === undefined ? -Infinity : cz + p.sea;
  const wet = (z: number, pad = 0) => z < seaZ + pad;             // in the sea (or too close to the shore to build)
  const cut = (p.clear ?? []) as [number, number, number, number][];   // clear: [[x0, z0, x1, z1], ...] ground kept free of houses, streets and water
  const kept = (x: number, z: number, pad = 0) => cut.some(([a, b, c, d]) => x > a - pad && x < c + pad && z > b - pad && z < d + pad) || Math.hypot(x - cx, z - cz) < keep + pad || wet(z, pad + 6);
  // instanced batches: one mesh per (geometry, material kind)
  type Batch = { geo: THREE.BufferGeometry; mats: THREE.Matrix4[]; cols: THREE.Color[]; glow?: boolean };
  const batches: Record<string, Batch> = {
    flat: { geo: new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), mats: [], cols: [] },
    box: { geo: new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, 0), mats: [], cols: [] },
    roof: { geo: new THREE.CylinderGeometry(0.0001, 0.75, 1, 4, 1).rotateY(Math.PI / 4).scale(1, 1, 1).translate(0, 0.5, 0), mats: [], cols: [] },
    ball: { geo: new THREE.IcosahedronGeometry(1, 1), mats: [], cols: [] },
    cone: { geo: new THREE.ConeGeometry(1, 1, 7).translate(0, 0.5, 0), mats: [], cols: [] },
    hill: { geo: new THREE.ConeGeometry(1, 1, 9, 1).translate(0, 0.5, 0), mats: [], cols: [] },
    lamp: { geo: new THREE.BoxGeometry(1, 1, 1), mats: [], cols: [], glow: true },
  };
  const put = (b: string, x: number, y: number, z: number, sx: number, sy: number, sz: number, c: THREE.Color, yaw = 0) => {
    m.compose(v.set(x, y, z), q.setFromEuler(e.set(0, yaw, 0)), s.set(sx, sy, sz));
    batches[b].mats.push(m.clone()); batches[b].cols.push(c);
  };
  // ground: a huge plain + a patchwork of fields (outside the town), slightly stacked so they never z-fight
  // (the set's own 900x900 ground sits at y 0: the whole landscape lies just above it, with a square hole over the real set)
  const W = far * 2.4, hole = keep;
  if (p.seaY !== undefined && p.sea !== undefined) put("flat", cx, 0.01, (seaZ + cz + W / 2) / 2, W, 0.02, cz + W / 2 - seaZ, col(th.ground));   // a low sea: land only behind the coast
  else {
  put("flat", cx, 0.01, cz - (W / 4 + hole / 2), W, 0.02, W / 2 - hole, col(th.ground));
  put("flat", cx, 0.01, cz + (W / 4 + hole / 2), W, 0.02, W / 2 - hole, col(th.ground));
  put("flat", cx - (W / 4 + hole / 2), 0.01, cz, W / 2 - hole, 0.02, hole * 2, col(th.ground));
  put("flat", cx + (W / 4 + hole / 2), 0.01, cz, W / 2 - hole, 0.02, hole * 2, col(th.ground));
  }
  let layer = 0;
  for (let i = 0; i < 420; i++) {
    const a = r() * Math.PI * 2, d = town * 0.9 + Math.pow(r(), 0.8) * (far - town * 0.9), x = cx + Math.cos(a) * d, z = cz + Math.sin(a) * d;
    if (wet(z, 40)) continue;
    put("flat", x, 0.02 + (layer++ % 40) * 0.0008, z, 30 + r() * 70, 0.02, 24 + r() * 60, col(pick(th.fields), 0.9 + r() * 0.2), r() * 0.5 - 0.25);
  }
  // river: a winding band across the map (avoiding the set), with two bridges inside the town
  const rv = (t: number) => [cx + (t - 0.5) * far * 2, cz + town * 0.55 + Math.sin(t * 7 + seed) * 60 + Math.sin(t * 17) * 18] as [number, number];
  const RW = p.river === false ? 0 : 16;
  if (RW) for (let i = 0; i < 90; i++) {
    const [x0, z0] = rv(i / 90), [x1, z1] = rv((i + 1) / 90), L = Math.hypot(x1 - x0, z1 - z0);
    if (wet(Math.min(z0, z1)) || (cut.length && kept((x0 + x1) / 2, (z0 + z1) / 2, 10))) continue;
    put("flat", (x0 + x1) / 2, 0.065, (z0 + z1) / 2, L + 2, 0.03, RW, col(th.water, 1.0), -Math.atan2(z1 - z0, x1 - x0));
  }
  const nearRiver = (x: number, z: number) => RW > 0 && Math.abs(z - rv((x - cx) / (far * 2) + 0.5)[1]) < RW / 2 + 5;
  // town: a street grid with blocks of houses; streets get lamps (glowing dots that read as a lit town from the sky at night)
  const B = th.block, ST = 5;
  for (let gx = -Math.ceil(town / B); gx <= Math.ceil(town / B); gx++) {
    for (let gz = -Math.ceil(town / B); gz <= Math.ceil(town / B); gz++) {
      const bx = cx + gx * B, bz = cz + gz * B, d = Math.hypot(bx - cx, bz - cz);
      if (d > town * (0.85 + 0.3 * r())) continue;
      // streets on two sides of every block
      if (!kept(bx, bz + B / 2, B / 2)) put("flat", bx, 0.06, bz + B / 2, B, 0.03, ST, col(th.street));
      if (!kept(bx + B / 2, bz, B / 2)) put("flat", bx + B / 2, 0.061, bz, ST, 0.03, B, col(th.street));
      if (night) for (let k = 0; k < 3; k++) {
        const lx = bx - B / 2 + (k + 0.5) * B / 3, lz = bz + B / 2 + (r() < 0.5 ? -1 : 1) * (ST / 2 + 0.6);
        if (!kept(lx, lz, 4)) put("lamp", lx, 1.2, lz, 0.9, 0.9, 0.9, new THREE.Color(th.light).multiplyScalar(2.2 + r()));
      }
      if (kept(bx, bz, B * 0.8) || nearRiver(bx, bz)) continue;
      if (finish.premium) {                                          // premium: no bare ground. A garden plot behind the houses, trees along the streets
        const t0 = rng(gx * 977 + gz * 131 + 9);
        put("flat", bx + (t0() - 0.5) * 3, 0.055, bz + (t0() - 0.5) * 3, (B - ST) * (0.7 + 0.25 * t0()), 0.03, (B - ST) * (0.6 + 0.3 * t0()), col(pick2(th.fields, t0), 0.75 + t0() * 0.2));
        for (let k = 0; k < 7; k++) { const t = 1.0 + t0() * 1.5, side = t0() < 0.5, o = (t0() - 0.5) * (B - ST - 2), e = (t0() < 0.5 ? -1 : 1) * (B / 2 - ST / 2 - 1.2); put("ball", bx + (side ? o : e), t * 1.1, bz + (side ? e : o), t, t * (0.9 + 0.9 * t0()), t, col(pick2(th.trees, t0), 0.95 + t0() * 0.35)); }
      }
      // 2-4 houses per block, or a little park (trees) now and then
      const park = r() < 0.12;
      const n = park ? 5 : 2 + Math.floor(r() * 3);
      for (let k = 0; k < n; k++) {
        const hx = bx + (r() - 0.5) * (B - ST - 8), hz = bz + (r() - 0.5) * (B - ST - 8);
        if (park) { const t = 2.5 + r() * 2.5; put("ball", hx, t * 0.9, hz, t, t * 0.85, t, col(pick(th.trees), 0.9 + r() * 0.2)); continue; }
        const w = 6 + r() * 6, dd = 5 + r() * 5, h = th.houseH[0] + r() * (th.houseH[1] - th.houseH[0]), yaw = (Math.floor(r() * 2) * Math.PI) / 2 + (r() - 0.5) * 0.08;
        put("box", hx, 0, hz, w, h, dd, col(th.walls, 0.85 + r() * 0.2), yaw);
        if (p.theme === "city" || p.theme === "desert") put("box", hx, h, hz, w * 0.96, 0.4, dd * 0.96, col(pick(th.roofs), 0.9 + r() * 0.2), yaw);
        else put("roof", hx, h, hz, w * 1.25, Math.min(w, dd) * 0.45, dd * 1.25, col(pick(th.roofs), 0.9 + r() * 0.2), yaw);
        if (night && r() < 0.55) put("lamp", hx + (r() - 0.5) * w * 0.6, h * 0.55, hz + dd / 2 + 0.05, 1.0, 0.8, 0.12, new THREE.Color(th.light).multiplyScalar(1.4 + r() * 0.8));
      }
    }
  }
  // bridges over the river inside the town
  if (RW) for (const t of [0.5 - 90 / (far * 2), 0.5 + 70 / (far * 2)]) { const [x, z] = rv(t); if (wet(z)) continue; put("box", x, 0, z, 7, 0.9, RW + 8, col("#7a5a3a")); }
  // forests: clumps of trees around the town and on the hills
  for (let c = 0; c < 26; c++) {
    const a = r() * Math.PI * 2, d = town * 0.95 + r() * (far * 0.7 - town), fx = cx + Math.cos(a) * d, fz = cz + Math.sin(a) * d, rad = 25 + r() * 55;
    for (let k = 0; k < 70; k++) {
      const x = fx + (r() - 0.5) * rad * 2, z = fz + (r() - 0.5) * rad * 2, t = 3 + r() * 4;
      if (nearRiver(x, z) || wet(z, 3)) continue;
      if (th.treeShape === "cone") put("cone", x, 0, z, t * 0.8, t * 3, t * 0.8, col(pick(th.trees), 0.9 + r() * 0.2));
      else if (th.treeShape === "palm") { put("box", x, 0, z, 0.6, t * 2, 0.6, col("#8a6a48")); put("ball", x, t * 2, z, t * 0.9, t * 0.35, t * 0.9, col(pick(th.trees))); }
      else put("ball", x, t * 0.8, z, t, t * 0.8, t, col(pick(th.trees), 0.9 + r() * 0.2));
    }
  }
  // hills and a ring of mountains (snow caps for the snow theme / tall ones)
  if (p.hills !== false) for (let k = 0; k < 40; k++) {
    const a = r() * Math.PI * 2, d = far * (0.55 + r() * 0.5), x = cx + Math.cos(a) * d, z = cz + Math.sin(a) * d;
    const rad = 60 + r() * 120, h = rad * (0.35 + r() * 0.5);
    if (wet(z, rad)) continue;
    put("hill", x, -1, z, rad, h, rad, col(pick(th.hills), 0.85 + r() * 0.25), r() * 6);
    if (th.snowCaps || h > 90) put("hill", x, -1 + h * 0.7, z, rad * 0.3, h * 0.3, rad * 0.3, col("#f4f8fc"), r() * 6);
  }
  // the open sea: one plane over everything beyond the coast (above the fields), a sand strip along the shore (not over the set),
  // and boats with white wakes so the water reads as sea from 480 studs up
  if (p.sea !== undefined) {
    const sy = p.seaY ?? 0.07;                                      // sea level: a set with decks at y 0 puts its water lower (BYZ_HARBOUR: -1.25)
    put("flat", cx, sy, seaZ - W / 4, W, 0.02, W / 2, col(th.water));
    if (p.seaY === undefined) for (const sgn of [-1, 1]) put("flat", cx + sgn * (W / 4 + keep / 2 + 2), 0.072, seaZ + 4, W / 2 - keep - 4, 0.02, 9, col("#e8d6a6"));
    for (let k = 0; k < 16; k++) {
      const x = cx + (r() - 0.5) * far * 1.2, z = seaZ - 50 - r() * far * 0.6, yaw = r() * Math.PI, L = 6 + r() * 8;
      if (Math.hypot(x - cx, z - cz) < keep + 40) continue;
      put("box", x, sy, z, L * 0.35, 1.2, L, col(pick(["#f4f4f0", "#e8e0d0", "#d8503a", "#3a6ab8"])), yaw);
      put("flat", x + Math.sin(yaw) * L * 1.6, sy + 0.005, z + Math.cos(yaw) * L * 1.6, L * 0.25, 0.01, L * 2.4, col("#ffffff", 0.9), yaw);
    }
  }
  for (const [name, b] of Object.entries(batches)) {
    if (!b.mats.length) continue;
    const mat = b.glow ? new THREE.MeshBasicMaterial({ toneMapped: false, fog: false })
      : new THREE.MeshStandardMaterial({ roughness: name === "flat" ? 0.95 : 0.85, flatShading: name === "hill" || name === "ball" || name === "roof" });
    const im = new THREE.InstancedMesh(b.geo, mat, b.mats.length);
    b.mats.forEach((mm, i) => { im.setMatrixAt(i, mm); im.setColorAt(i, b.cols[i]); });
    im.castShadow = false; im.receiveShadow = false; im.frustumCulled = false;
    g.add(im);
  }
  const show: [number, number] | undefined = p.show;
  return { object: g, update: (f: number) => { g.visible = !show || (f >= show[0] && f < show[1]); } };
});
