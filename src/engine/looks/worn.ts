// Wear for big floors (premium): patches rubbed pale by feet, dark grime, hairline cracks and slow colour drift, computed from the position in
// the WORLD, so nothing repeats with the texture tile. Used by "wetfloor" and by props with tex: { ..., wear: 0..1 }.
import * as THREE from "three";

const NOISE = `
float wnH(vec2 p){ vec3 q = fract(vec3(p.xyx) * 0.1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); }
float wnN(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(wnH(i), wnH(i + vec2(1, 0)), f.x), mix(wnH(i + vec2(0, 1)), wnH(i + vec2(1, 1)), f.x), f.y); }
vec2 wnV(vec2 p){ vec2 i = floor(p); return i + vec2(wnH(i), wnH(i + 57.3)); }
// distance to the nearest edge between irregular shards: straight, branching, angular breaks
float wnE(vec2 p){ vec2 c = floor(p), a = vec2(0.0); float d1 = 9.0, e = 9.0;
  for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { vec2 q = wnV(c + vec2(x, y)) - p; float d = dot(q, q); if (d < d1) { d1 = d; a = q; } }
  for (int y = -2; y <= 2; y++) for (int x = -2; x <= 2; x++) { vec2 q = wnV(c + vec2(x, y)) - p, m = q - a; if (dot(m, m) > 0.0001) e = min(e, dot(0.5 * (a + q), normalize(m))); }
  return e; }
float wnF(vec2 p){ return wnN(p) * 0.55 + wnN(p * 2.13 + 7.1) * 0.27 + wnN(p * 4.31 + 3.7) * 0.18; }
`;
/** soft = sand and snow: only drift and trodden patches, no cracks */
export function wearDown(mat: THREE.MeshStandardMaterial, amount: number, soft = false) {
  if (amount <= 0) return;
  const before = mat.onBeforeCompile;
  mat.onBeforeCompile = (sh, r) => {
    before?.call(mat, sh, r);
    sh.uniforms.uWear = { value: amount };
    sh.vertexShader = sh.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vWearP;")
      .replace("#include <begin_vertex>", "#include <begin_vertex>\nvWearP = (modelMatrix * vec4(position, 1.0)).xyz;");
    sh.fragmentShader = sh.fragmentShader.replace("#include <common>", `#include <common>\nvarying vec3 vWearP; uniform float uWear; float wearRough = 0.0;${NOISE}`)
      .replace("#include <map_fragment>", `#include <map_fragment>
      { vec2 wp = vWearP.xz + vWearP.y * vec2(0.71, 1.31);
        float drift = wnF(wp * 0.07), pale = wnF(wp * 0.21 + 11.0), grime = wnF(wp * 0.34 + 41.0), fine = wnF(wp * 2.6);
        float lum = dot(diffuseColor.rgb, vec3(0.3, 0.6, 0.1));
        float worn = smoothstep(0.52, 0.66, pale + (fine - 0.5) * 0.22), dirt = smoothstep(0.54, 0.72, grime + (fine - 0.5) * 0.18);
        diffuseColor.rgb *= 1.0 + uWear * (drift - 0.5) * ${soft ? "0.5" : "0.8"};
        diffuseColor.rgb = mix(diffuseColor.rgb, mix(diffuseColor.rgb, vec3(lum), 0.35) * 1.3 + 0.02, worn * uWear * ${soft ? "0.45" : "0.8"});
        diffuseColor.rgb *= 1.0 - dirt * uWear * ${soft ? "0.12" : "0.34"};
        ${soft ? "" : `vec2 cp = wp * 0.3 + (vec2(wnN(wp * 1.7), wnN(wp * 1.7 + 31.0)) - 0.5) * 0.16; float web = wnE(cp), wide = fwidth(web) + 0.0015;
        float crack = (1.0 - smoothstep(wide * 0.5, wide * 1.5, web)) * smoothstep(0.56, 0.68, wnN(wp * 0.16 + 5.0) * 0.7 + wnN(wp * 0.7 + 9.0) * 0.3);
        diffuseColor.rgb *= 1.0 - crack * uWear * 0.55;`}
        wearRough = worn * 0.12 - dirt * 0.16; }`)
      .replace("#include <roughnessmap_fragment>", "#include <roughnessmap_fragment>\nroughnessFactor = clamp(roughnessFactor + wearRough * uWear, 0.08, 1.0);");
  };
  mat.customProgramCacheKey = () => `worn${soft ? "S" : "H"}`;
  mat.needsUpdate = true;
}
