// A GPU-free DOM for running the engine in Node (scripts/collide.ts): textures are drawn on canvases nobody looks at.
const fakeCtx = (canvas: unknown) => new Proxy({ canvas } as Record<string | symbol, unknown>, {
  get(t, k) {
    if (k in t) return t[k];
    if (k === "createImageData") return (w: number | { width: number; height: number }, h?: number) => {
      const W = typeof w === "number" ? w : w.width, H = typeof w === "number" ? h! : w.height;
      return { width: W, height: H, data: new Uint8ClampedArray(W * H * 4) };
    };
    if (k === "getImageData") return (_x: number, _y: number, w: number, h: number) => ({ width: w, height: h, data: new Uint8ClampedArray(w * h * 4) });
    if (k === "measureText") return (s: string) => ({ width: s.length * 10, actualBoundingBoxAscent: 10, actualBoundingBoxDescent: 2, actualBoundingBoxLeft: 0, actualBoundingBoxRight: s.length * 10 });
    if (k === "createLinearGradient" || k === "createRadialGradient" || k === "createConicGradient" || k === "createPattern") return () => ({ addColorStop() {} });
    if (k === "getTransform") return () => ({ a: 1, b: 0, c: 0, d: 1, e: 0, f: 0 });
    if (k === "isPointInPath" || k === "isPointInStroke") return () => false;
    return () => undefined;
  },
  set(t, k, v) { t[k] = v; return true; },
});
class FakeCanvas {
  width = 300; height = 150; style = {}; private ctx?: unknown;
  getContext() { return (this.ctx ??= fakeCtx(this)); }
  toDataURL() { return ""; }
  addEventListener() {}
  removeEventListener() {}
}
const g = globalThis as Record<string, unknown>;
g.document = { createElement: (tag: string) => (tag === "canvas" ? new FakeCanvas() : { style: {}, setAttribute() {}, appendChild() {} }), createElementNS: () => new FakeCanvas() };
g.window ??= globalThis;
g.ImageData ??= class { constructor(public data: Uint8ClampedArray, public width: number, public height: number) {} };
g.Image ??= class { width = 1; height = 1; addEventListener() {} };
g.HTMLCanvasElement ??= FakeCanvas;
g.self ??= globalThis;
export {};
