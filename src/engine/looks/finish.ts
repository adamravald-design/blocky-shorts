// Whether the shot being built uses the premium finish (look.bevel). Set by buildShot before anything is built, read by the parts that
// have a richer version of themselves (hair, crowds). Off = every older video renders exactly as before.
export const finish = { premium: false };

/** images the engine needs before its first frame (loaded once by CanvasHost): the baked cloud strip */
export const images: Record<string, HTMLImageElement> = {};
export const loadImages = (urls: Record<string, string>) => Promise.all(Object.entries(urls).filter(([k]) => !images[k]).map(async ([k, url]) => {
  const im = new Image(); im.src = url; await im.decode(); images[k] = im;
}));
