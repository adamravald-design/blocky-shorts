// Crowd clothing (premium): every member of an instanced crowd gets their own garment, drawn in the shader from the position on the body, so a
// whole crowd still costs one draw call per body part. Garments: 0 plain, 1 stripes, 2 plaid, 3 pin stripes, 4 open jacket over a shirt, 5 belt and
// hem, 6 sash, 7 check, 8 jersey band, 9 yoke, 10 dots, 11 apron. Legs: 0 plain, 1 side stripe, 2 patches, 3 rolled cuffs, 4 plaid, 5 shorts.
// Sleeves end where `cut` says: bare forearms, hands and shoes are real.
import * as THREE from "three";

const HEAD = `
varying vec3 vCP; varying vec3 vCN; varying vec3 vC2; varying vec3 vC3; varying vec3 vPat;`;
const FN = `
float cBand(float x, float w){ float a = fwidth(x) + 0.001, f = abs(fract(x) - 0.5); return 1.0 - smoothstep(w * 0.5 - a, w * 0.5 + a, f); }
float cIn(float x, float a, float b){ float e = fwidth(x) + 0.001; return smoothstep(a - e, a + e, x) * (1.0 - smoothstep(b - e, b + e, x)); }
float cPlaid(float s, float y){ return clamp(0.45 * cBand(s, 0.5) + 0.45 * cBand(y, 0.5) + 0.35 * cBand(s + 0.5, 0.08) + 0.35 * cBand(y + 0.5, 0.08), 0.0, 1.0); }`;
const TORSO = `
  float s = abs(vCN.x) > 0.6 ? vCP.z : vCP.x, y = vCP.y, id = floor(vPat.x + 0.5), k = vPat.z, m = 0.0; bool front = vCN.z > 0.5;
  if (id == 1.0) m = cBand(y * 2.2 * k, 0.5);
  else if (id == 2.0) m = cPlaid(s * 1.7 * k, y * 1.7 * k);
  else if (id == 3.0) m = cBand(s * 3.0 * k, 0.28);
  else if (id == 4.0) m = front ? max(cIn(s, -0.3 - 0.1 * y, 0.3 + 0.1 * y), 0.0) : 0.0;
  else if (id == 5.0) m = max(cIn(y, -0.72, -0.48), cIn(y, -1.1, -0.93));
  else if (id == 6.0) m = max(abs(vCN.z) > 0.5 ? cIn(s * sign(vCN.z) + y * 0.95, -0.2, 0.2) : 0.0, cIn(y, -0.9, -0.7));
  else if (id == 7.0) m = abs(cBand(s * 1.25 * k, 0.5) - cBand(y * 1.25 * k, 0.5));
  else if (id == 8.0) m = max(cIn(y, 0.02, 0.42), 0.0);
  else if (id == 9.0) m = max(cIn(y, 0.5, 1.1), cIn(y, -1.1, -0.9));
  else if (id == 10.0) { vec2 q = fract(vec2(s, y) * 2.6 * k + vec2(0.5 * floor(mod(y * 2.6 * k, 2.0)), 0.0)) - 0.5; float a = fwidth(y) * 2.6; m = 1.0 - smoothstep(0.2 - a, 0.2 + a, length(q)); }
  else if (id == 11.0) m = front ? cIn(s, -0.66, 0.66) * cIn(y, -1.1, 0.5) : cIn(y, -0.55, -0.4);
  vec3 cloth = mix(vColor.rgb, vC2, m);
  if (id == 4.0 && front) cloth *= 1.0 - 0.55 * max(cIn(s, -0.36 - 0.1 * y, -0.3 - 0.1 * y), cIn(s, 0.3 + 0.1 * y, 0.36 + 0.1 * y));`;
const ARM = `
  float s = abs(vCN.x) > 0.6 ? vCP.z : abs(vCP.x) - 0.5, y = vCP.y, id = floor(vPat.x + 0.5), k = vPat.z, cut = -vPat.y, m = 0.0;
  if (id == 1.0) m = cBand(y * 2.2 * k, 0.5); else if (id == 2.0) m = cPlaid(s * 1.7 * k, y * 1.7 * k); else if (id == 3.0) m = cBand(s * 3.0 * k, 0.28);
  else if (id == 7.0) m = abs(cBand(s * 1.25 * k, 0.5) - cBand(y * 1.25 * k, 0.5)); else if (id == 8.0) m = cIn(y, -0.98, -0.58); else if (id == 9.0) m = cIn(y, -0.5, 0.1);
  else if (id == 5.0 || id == 11.0) m = cIn(y, cut - 0.1, cut + 0.14);
  vec3 cloth = mix(vColor.rgb, vC2, m);
  float bare = 1.0 - smoothstep(cut - 0.012, cut + 0.012, y);
  cloth *= 1.0 - 0.4 * cIn(y, cut, cut + 0.07);
  cloth = mix(cloth, vC3 / max(mapShade, 0.35), bare); bareSkin = bare;`;
const LEG = `
  float s = abs(vCN.x) > 0.6 ? vCP.z : vCP.x, y = vCP.y, id = floor(vPat.x + 0.5), k = vPat.z, m = 0.0;
  if (id == 1.0) m = abs(vCN.x) > 0.6 ? cIn(s, -0.14, 0.14) : 0.0; else if (id == 2.0) m = vCN.z > 0.5 ? cIn(s, -0.3 + 0.1 * vPat.y, 0.16) * cIn(y, -1.16, -0.78) : 0.0;
  else if (id == 3.0) m = cIn(y, -1.66, -1.42); else if (id == 4.0) m = cPlaid(s * 1.7 * k, y * 1.7 * k);
  vec3 cloth = mix(vColor.rgb, vC2, m);
  if (id == 5.0) cloth = mix(cloth, vC2, 1.0 - smoothstep(-0.92, -0.9, y));
  float shoe = 1.0 - smoothstep(-1.67, -1.65, y); cloth = mix(cloth, mix(vC3, vec3(0.75), cIn(y, -2.1, -1.92)), shoe);`;

/** garments that make sense per crowd: torso ids, leg ids, second colours, sleeve lengths (1.64 = to the wrist) */
export const WARDROBE: Record<string, { torso: number[]; legs: number[]; accents: string[]; sleeves: number[]; shoes: string[] }> = {
  fire: { torso: [0, 1, 2, 4, 4, 7, 8, 9], legs: [0, 0, 1, 2, 3], accents: ["#f4ead2", "#1c1a1a", "#f2c84a", "#7a1218"], sleeves: [1.64, 1.64, 0.9], shoes: ["#1c1a1a", "#5a3a22", "#e8e2d6"] },
  water: { torso: [0, 1, 2, 3, 4, 4, 7, 8, 9, 10], legs: [0, 0, 1, 2, 3, 4], accents: ["#f4f4ee", "#16324a", "#f2c84a", "#0f5a58"], sleeves: [1.64, 1.64, 0.9], shoes: ["#2a2a30", "#e8e6e0", "#6a3f9c"] },
  egypt: { torso: [0, 0, 5, 5, 6, 9], legs: [5, 5, 3], accents: ["#f2ead8", "#2a6aa8", "#d8a23a", "#b03a2a"], sleeves: [0.05, 0.05, 0.7], shoes: ["#8a6038", "#a87848"] },
  han: { torso: [4, 4, 5, 6, 9], legs: [0, 3], accents: ["#e8dcc0", "#c89a3a", "#1a1a20", "#7a1e1e"], sleeves: [1.7], shoes: ["#16161a", "#2a2420"] },
  byz: { torso: [5, 5, 6, 9, 11], legs: [0, 3, 2], accents: ["#e8b850", "#f2e6c8", "#5a3a22"], sleeves: [1.64, 0.9], shoes: ["#4a2e1c", "#6a4428"] },
  arab: { torso: [0, 3, 5, 6, 6, 1], legs: [0, 3], accents: ["#e0b040", "#7a2a22", "#efe6d0", "#1f4a3a"], sleeves: [1.64, 1.2], shoes: ["#6a4428", "#8a5a34"] },
  sea: { torso: [1, 1, 0, 2, 4, 5, 11, 3], legs: [0, 1, 2, 3, 3], accents: ["#f4f0e4", "#1d3a5c", "#d8a23a", "#b8402e"], sleeves: [1.64, 0.9, 1.1], shoes: ["#3a2a20", "#22303c", "#7a5634"] },
  winter: { torso: [2, 2, 4, 8, 9, 7, 5, 1], legs: [0, 0, 2, 4], accents: ["#f2ece0", "#8a2a24", "#2a4a3a", "#d0a050"], sleeves: [1.7], shoes: ["#3a2a20", "#22222a", "#6a4a30"] },
  market: { torso: [6, 5, 3, 1, 4, 11, 0, 9], legs: [0, 3, 5, 2], accents: ["#f0e2c0", "#1f6a78", "#d8962a", "#a83a2a"], sleeves: [1.64, 0.9, 1.2], shoes: ["#7a5030", "#a8784a", "#4a3020"] },
};

/** teach a crowd material the garments. The geometry needs instanced attributes aPat [garment, sleeve, scale], aC2, aC3 (skin on arms, shoes on legs) */
export function dressCrowd(mat: THREE.MeshStandardMaterial, part: "front" | "arm" | "leg") {
  mat.onBeforeCompile = (sh) => {
    sh.vertexShader = sh.vertexShader.replace("#include <common>", `#include <common>\nattribute vec3 aPat; attribute vec3 aC2; attribute vec3 aC3;${HEAD}`)
      .replace("#include <begin_vertex>", "#include <begin_vertex>\nvCP = position; vCN = normal; vPat = aPat; vC2 = aC2; vC3 = aC3;");
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", `#include <common>${HEAD}${FN}`)
      .replace("#include <color_fragment>", `float bareSkin = 0.0, mapShade = dot(diffuseColor.rgb, vec3(0.333));\n{ ${part === "front" ? TORSO : part === "arm" ? ARM : LEG}\n diffuseColor.rgb *= cloth; }`);
  };
  mat.customProgramCacheKey = () => `crowd-${part}`;
}
