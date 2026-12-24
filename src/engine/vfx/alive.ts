// How a heavy, living thing moves between its keys (2026-12-24, owner: "doesn't feel smooth"). The old way eased to a dead stop at every key, like a puppet.
//   glide  one flowing path through all keys: it only comes to rest where the keys hold or turn round
//   alive  the body leads, the head and hands follow through springs, weight shifts off a lifted hand, the chest breathes, the head is never quite still
// The whole take is worked out once from frame -60 and then only read, so any frame (and the fractions motion blur asks for) is always the same.
import { noise, smooth } from "./giant";

type K = number[][];
export function glide(k: K, f: number, at: number): number {
  const n = k.length; if (f <= k[0][0]) return k[0][at]; if (f >= k[n - 1][0]) return k[n - 1][at];
  let i = 0; while (f > k[i + 1][0]) i++;
  const h = (j: number) => Math.max(1e-6, k[j + 1][0] - k[j][0]), d = (j: number) => (k[j + 1][at] - k[j][at]) / h(j);
  const m = (j: number) => { if (j <= 0 || j >= n - 1) return 0; const a = d(j - 1), b = d(j); if (a * b <= 0) return 0; const w1 = 2 * h(j) + h(j - 1), w2 = h(j) + 2 * h(j - 1); return (w1 + w2) / (w1 / a + w2 / b); };
  const H = h(i), t = (f - k[i][0]) / H, t2 = t * t, t3 = t2 * t;
  return (2 * t3 - 3 * t2 + 1) * k[i][at] + (t3 - 2 * t2 + t) * H * m(i) + (3 * t2 - 2 * t3) * k[i + 1][at] + (t3 - t2) * H * m(i + 1);
}

export type Pose = { body: number[]; head: number[]; look: number[]; hands: number[][]; lift: number[]; breath: number; pull: number[] };
/** p.quick [[f0, f1], ...]: the frames where he snaps instead of creeping. p.idle 0..1: how much he breathes and sways */
export function alive(p: { head: K; look: K; body: K; hands: K[]; quick?: [number, number][]; idle?: number }, u: number, seed = 1) {
  const F0 = -60, T: Pose[] = [], idle = p.idle ?? 1, at3 = (k: K, f: number) => [glide(k, f, 1), glide(k, f, 2), glide(k, f, 3)];
  const spring = (x: number[], hz: number, z: number) => { const v = x.map(() => 0); return { x, v, to(g: number[], fast: number) { const w = 2 * Math.PI * hz * fast, dt = 1 / 240; for (let s = 0; s < 8; s++) for (let i = 0; i < x.length; i++) { v[i] += (w * w * (g[i] - x[i]) - 2 * z * w * v[i]) * dt; x[i] += v[i] * dt; } } }; };
  const n1 = (f: number, k: number) => noise(f, k * 7.3 + seed, 3.1);
  const B = spring(at3(p.body, F0), 1.5, 0.95), H = spring(at3(p.head, F0), 2.1, 0.8), L = spring(at3(p.look, F0), 2.0, 0.66), W = p.hands.map((k) => spring(at3(k, F0), 4.2, 0.95));
  const step = (f: number) => {
    const fast = (p.quick ?? []).some(([a, b]) => f >= a && f < b) ? 3.2 : 1, br = Math.sin((f / 92) * Math.PI * 2), hk = p.hands.map((k) => at3(k, f)), was = p.hands.map((k) => at3(k, f - 1));
    const lift = hk.map((h, i) => smooth(0.05 * u, 0.9 * u, Math.hypot(h[0] - was[i][0], h[1] - was[i][1], h[2] - was[i][2])));             // 0 = he leans on it, 1 = it is in the air
    const b = at3(p.body, f), h = at3(p.head, f), l = at3(p.look, f), b0 = [...b];
    b[0] += u * (2.6 * (lift[0] - lift[1]) + idle * 1.5 * n1(f * 0.012, 1)); b[1] += u * (-1.8 * Math.max(...lift) + idle * 0.8 * br); b[2] += u * idle * 1.0 * n1(f * 0.014, 2);
    B.to(b, fast); const drag = B.x.map((x, i) => x - b0[i]);
    H.to(h.map((x, i) => x + 0.4 * drag[i] + u * idle * [0.7, 0.55, 0.5][i] * n1(f * 0.021, 4 + i)), fast);
    L.to(l.map((x, i) => x + idle * [2.2, 3.0, 3.4][i] * n1(f * 0.019, 8 + i)), fast); W.forEach((w, i) => w.to(hk[i], 1));
    T.push({ body: [...B.x], head: [...H.x], look: [...L.x], hands: W.map((w) => [...w.x]), lift, breath: idle * br, pull: H.v.map((v) => v / 30) });
  };
  const mix = (a: number[], b: number[], t: number) => a.map((x, i) => x + (b[i] - x) * t);
  return (f: number): Pose => {
    const q = Math.max(0, f - F0), i = Math.floor(q), t = q - i; while (T.length < i + 2) step(F0 + T.length); const a = T[i], b = T[i + 1]; if (t < 1e-4) return a;
    return { body: mix(a.body, b.body, t), head: mix(a.head, b.head, t), look: mix(a.look, b.look, t), hands: a.hands.map((h, k) => mix(h, b.hands[k], t)), lift: mix(a.lift, b.lift, t), breath: a.breath + (b.breath - a.breath) * t, pull: mix(a.pull, b.pull, t) };
  };
}
