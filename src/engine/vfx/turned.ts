// Turned (lathe) solids with soft corners and flat faces.
import * as THREE from "three";

/** replace every corner of a profile by a small arc of radius r (points already closer than that are left alone) */
export function softProfile(p: [number, number][], r: number): [number, number][] {
  if (r <= 0) return p;
  const out: [number, number][] = [p[0]];
  for (let i = 1; i < p.length - 1; i++) {
    const [ax, ay] = p[i - 1], [bx, by] = p[i], [cx, cy] = p[i + 1], la = Math.hypot(ax - bx, ay - by), lc = Math.hypot(cx - bx, cy - by), k = Math.min(r, la * 0.48, lc * 0.48);
    if (k < 1e-4) { out.push(p[i]); continue; }
    const s: [number, number] = [bx + ((ax - bx) / la) * k, by + ((ay - by) / la) * k], e: [number, number] = [bx + ((cx - bx) / lc) * k, by + ((cy - by) / lc) * k];
    for (let j = 0; j <= 4; j++) { const t = j / 4, u = 1 - t; out.push([u * u * s[0] + 2 * u * t * bx + t * t * e[0], u * u * s[1] + 2 * u * t * by + t * t * e[1]]); }
  }
  out.push(p[p.length - 1]);
  return out;
}
/** a turned solid whose flat parts stay flat: every profile segment longer than a corner arc keeps its own normals */
export function turned(profile: [number, number][], round = 0.05, sides = 48): THREE.BufferGeometry {
  const pts = softProfile(profile, round), n = pts.length, nor: [number, number][] = [];
  const seg = pts.slice(1).map((b, i) => { const a = pts[i], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return { n: [dy / l, -dx / l] as [number, number], l }; });
  for (let i = 0; i < n; i++) {                                     // the longer neighbour decides: long faces stay flat, the arcs carry the turn
    const a = seg[Math.max(0, i - 1)], b = seg[Math.min(n - 2, i)], wa = a.l * a.l, wb = b.l * b.l;
    const x = a.n[0] * wa + b.n[0] * wb, y = a.n[1] * wa + b.n[1] * wb, l = Math.hypot(x, y) || 1; nor.push([x / l, y / l]);
  }
  const g = new THREE.LatheGeometry(pts.map(([x, y]) => new THREE.Vector2(Math.max(0, x), y)), sides), N = g.attributes.normal, w = n;
  for (let s = 0; s <= sides; s++) { const a = (s / sides) * Math.PI * 2; for (let i = 0; i < w; i++) N.setXYZ(s * w + i, nor[i][0] * Math.sin(a), nor[i][1], nor[i][0] * Math.cos(a)); }
  g.userData.turned = { profile, round, sides };                      // premiumMeshes rebuilds far-away ones with fewer sides
  return g;
}
