import * as THREE from "three";
import { images } from "./finish";

export interface SkyParams {
  top: string;
  horizon: string;
  /** elevation (sin of angle, 0..1) at which the gradient reaches the top colour */
  gradientHeight: number;
  /** bright haze band hugging the horizon */
  haze: string;
  hazeHeight: number;
  cloudLight: string;
  cloudDark: string;
  /** 0 = clear, 1 = overcast */
  cloudCover: number;
  cloudScale: number;
  cloudSeed: number;
  /** 0..1: big billowing sunlit clouds standing on the horizon, on top of the flat layer */
  cumulus?: number;
  /** 0..1: the baked photo-like cumulus strip (public/skies/cumulus.webp, scripts/bake_sky.py) at this opacity, lit from sunFrom's side */
  baked?: number;
  /** degrees to slide the baked clouds sideways (pick which ones stand behind the scene; the sun side slides along) */
  bakedTurn?: number;
  /** direction the sun comes from (lights the cumulus) */
  sunFrom?: [number, number, number];
}

/** Procedural sky dome: vertical gradient + horizon haze + fBm clouds projected on a flat cloud layer. */
export function buildSky(p: SkyParams, radius = 9000): THREE.Mesh {
  let strip: THREE.Texture | null = null;
  if (p.baked && images.cumulus) {
    strip = new THREE.Texture(images.cumulus); strip.wrapS = THREE.RepeatWrapping; strip.minFilter = strip.magFilter = THREE.LinearFilter; strip.generateMipmaps = false; strip.needsUpdate = true;
  }
  const mat = new THREE.ShaderMaterial({
    side: THREE.BackSide,
    depthWrite: false,
    fog: false,
    uniforms: {
      uTop: { value: new THREE.Color(p.top) },
      uHorizon: { value: new THREE.Color(p.horizon) },
      uHaze: { value: new THREE.Color(p.haze) },
      uCloudLight: { value: new THREE.Color(p.cloudLight) },
      uCloudDark: { value: new THREE.Color(p.cloudDark) },
      uGradientHeight: { value: p.gradientHeight },
      uHazeHeight: { value: p.hazeHeight },
      uCover: { value: p.cloudCover },
      uScale: { value: p.cloudScale },
      uSeed: { value: p.cloudSeed },
      uCumulus: { value: p.cumulus ?? 0 },
      uStrip: { value: strip },
      uBaked: { value: strip ? p.baked : 0 },
      uTurn: { value: Math.atan2(p.sunFrom?.[2] ?? 0.6, p.sunFrom?.[0] ?? 0.5) / (Math.PI * 2) + (p.bakedTurn ?? 0) / 360 },
      uSun: { value: new THREE.Vector3(...(p.sunFrom ?? [0.5, 0.8, 0.6])).normalize() },
    },
    vertexShader: /* glsl */ `
      varying vec3 vDir;
      void main() {
        vDir = position;
        vec4 mv = modelViewMatrix * vec4(position, 0.0);   // rotate only: the dome follows the camera
        gl_Position = projectionMatrix * vec4(mv.xyz, 1.0);
        gl_Position.z = gl_Position.w;                      // push to the far plane
      }`,
    fragmentShader: /* glsl */ `
      varying vec3 vDir;
      uniform vec3 uTop, uHorizon, uHaze, uCloudLight, uCloudDark;
      uniform float uGradientHeight, uHazeHeight, uCover, uScale, uSeed, uCumulus;
      uniform vec3 uSun; uniform sampler2D uStrip; uniform float uBaked, uTurn;
      float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
      float noise(vec2 p) {
        vec2 i = floor(p), f = fract(p);
        vec2 u = f * f * (3.0 - 2.0 * f);
        return mix(mix(hash(i), hash(i + vec2(1, 0)), u.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), u.x), u.y);
      }
      float fbm(vec2 p) {
        float a = 0.5, s = 0.0;
        for (int i = 0; i < 6; i++) { s += a * noise(p); p = p * 2.03 + 17.0; a *= 0.5; }
        return s;
      }
      // billows: rounded lumps at several sizes, sampled in 3D on the sky dome (no seam in any direction)
      float hash3(vec3 p) { return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
      float noise3(vec3 p) {
        vec3 i = floor(p), f = fract(p), u = f * f * (3.0 - 2.0 * f);
        return mix(mix(mix(hash3(i), hash3(i + vec3(1, 0, 0)), u.x), mix(hash3(i + vec3(0, 1, 0)), hash3(i + vec3(1, 1, 0)), u.x), u.y),
                   mix(mix(hash3(i + vec3(0, 0, 1)), hash3(i + vec3(1, 0, 1)), u.x), mix(hash3(i + vec3(0, 1, 1)), hash3(i + vec3(1, 1, 1)), u.x), u.y), u.z);
      }
      float heap(vec3 d) {
        vec3 q = vec3(d.x, d.y * 1.9, d.z) * 4.2 + uSeed;
        float mass = noise3(q), s = 0.0, a = 0.5;
        vec3 r = q * 2.3;
        for (int i = 0; i < 5; i++) { s += a * (1.0 - abs(noise3(r) * 2.0 - 1.0)); r = r * 2.07 + 9.3; a *= 0.5; }
        return mass * 0.9 + s * 0.42 - 0.95 - smoothstep(0.25, 0.8, d.y) * 0.35 + uCumulus * 0.4;
      }
      void main() {
        vec3 d = normalize(vDir);
        float h = max(d.y, 0.0);
        vec3 col = mix(uHorizon, uTop, smoothstep(0.0, uGradientHeight, h));
        if (uCover > 0.0) {
          vec2 p = d.xz / (d.y + 0.12) * uScale + uSeed;
          float n = fbm(p);
          float edge = 1.0 - uCover;
          float c = smoothstep(edge - 0.12, edge + 0.18, n) * smoothstep(0.0, 0.05, d.y);
          float shade = smoothstep(0.2, 0.9, fbm(p * 2.3 + 5.0));
          col = mix(col, mix(uCloudDark, uCloudLight, shade), c);
        }
        if (uCumulus > 0.0 && d.y > 0.0) {
          float a = heap(d), body = smoothstep(0.0, 0.16, a);
          float lit = clamp(0.62 + (a - heap(normalize(d + uSun * 0.035 + vec3(0.0, 0.03, 0.0)))) * 4.5, 0.0, 1.0);   // the side facing the sun is bright
          col = mix(col, mix(uCloudDark, uCloudLight, lit), body * smoothstep(0.0, 0.04, d.y));
        }
        if (uBaked > 0.0 && d.y > -0.01) {
          float el = asin(clamp(d.y, 0.0, 1.0)) * 57.29578 / 64.0;                      // the strip covers 0..64 degrees
          if (el < 1.0) {
            vec3 k = texture2D(uStrip, vec2(atan(d.z, d.x) / 6.2831853 - uTurn, el)).rgb;   // R sunlight, G sky light, B opacity
            vec3 c = mix(uCloudDark, mix(uCloudDark, uCloudLight, 0.45), k.g);
            col = mix(col, mix(c, uCloudLight, k.r), smoothstep(0.05, 0.95, k.b) * uBaked * smoothstep(1.0, 0.85, el));
          }
        }
        col = mix(uHaze, col, smoothstep(0.0, uHazeHeight, h));
        gl_FragColor = vec4(col, 1.0);
      }`,
  });
  const mesh = new THREE.Mesh(new THREE.SphereGeometry(radius, 48, 24), mat);
  mesh.frustumCulled = false;
  mesh.renderOrder = -1000;
  return mesh;
}
