// Post chain: scene (HDR, linear, MSAA x4) -> selective bloom -> tone map + sRGB -> display-space grade.
// No vignette, grain, chromatic aberration or depth of field: the reference has none.
import * as THREE from "three";
import { EffectComposer } from "three/examples/jsm/postprocessing/EffectComposer.js";
import { RenderPass } from "three/examples/jsm/postprocessing/RenderPass.js";
import { UnrealBloomPass } from "three/examples/jsm/postprocessing/UnrealBloomPass.js";
import { OutputPass } from "three/examples/jsm/postprocessing/OutputPass.js";
import { ShaderPass } from "three/examples/jsm/postprocessing/ShaderPass.js";
import { GTAOPass } from "three/examples/jsm/postprocessing/GTAOPass.js";
import { BokehPass } from "three/examples/jsm/postprocessing/BokehPass.js";
export interface PostParams {
  /** "none" | "aces" | "agx" | "neutral" | "reinhard" */
  toneMapping: string;
  exposure: number;
  bloom: { strength: number; radius: number; threshold: number };
  /** ambient occlusion (contact darkening in creases and under feet). radius in studs; omit or intensity 0 = off */
  ao?: { radius: number; intensity: number; res?: number };
  /** depth of field (set per shot from camera.dof); focus distance is updated every frame from stage.focus */
  dof?: { aperture: number; maxblur?: number };
  /** Display-space grade applied after tone mapping + sRGB encoding (like a video grade). */
  grade: {
    saturation: number;
    contrast: number;
    /** screen-blended into RGB (0..1 display units): lifts blacks / tints shadows */
    lift: [number, number, number];
    /** multiplies RGB: tints highlights */
    gain: [number, number, number];
    gamma: number;
    vignette: number;
    /** film highlight roll-off: brightness above this level bends softly toward white instead of clipping (0..1; omit = off) */
    shoulder?: number;
  };
}

const TONE: Record<string, THREE.ToneMapping> = {
  none: THREE.NoToneMapping,
  aces: THREE.ACESFilmicToneMapping,
  agx: THREE.AgXToneMapping,
  neutral: THREE.NeutralToneMapping,
  reinhard: THREE.ReinhardToneMapping,
};

/** Final display-space grade: gain -> lift -> gamma -> contrast -> saturation -> vignette. */
const GradeShader = {
  uniforms: {
    tDiffuse: { value: null },
    uSaturation: { value: 1 },
    uContrast: { value: 1 },
    uLift: { value: new THREE.Vector3() },
    uGain: { value: new THREE.Vector3(1, 1, 1) },
    uGamma: { value: 1 },
    uVignette: { value: 0 },
    uShoulder: { value: 1 },
  },
  vertexShader: /* glsl */ `
    varying vec2 vUv;
    void main() { vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`,
  fragmentShader: /* glsl */ `
    uniform sampler2D tDiffuse;
    uniform float uSaturation, uContrast, uGamma, uVignette, uShoulder;
    uniform vec3 uLift, uGain;
    varying vec2 vUv;
    void main() {
      vec3 c = texture2D(tDiffuse, vUv).rgb;
      c = c * uGain + uLift * (1.0 - c);
      c = pow(max(c, 0.0), vec3(1.0 / uGamma));
      c = (c - 0.5) * uContrast + 0.5;
      float y = dot(c, vec3(0.2126, 0.7152, 0.0722));
      c = mix(vec3(y), c, uSaturation);
      if (uShoulder < 1.0) {                                       // hue-keeping: scale the whole colour by how far its brightest channel bends
        float m = max(c.r, max(c.g, c.b)), k = 1.0 - uShoulder;
        if (m > uShoulder) { float n = uShoulder + k * (1.0 - exp(-(m - uShoulder) / k)); c *= n / m; c = mix(c, vec3(n), 0.35 * (1.0 - exp(-(m - uShoulder) * 1.2))); }
      }
      vec2 d = vUv - 0.5;
      c *= 1.0 - uVignette * dot(d, d) * 2.0;
      gl_FragColor = vec4(clamp(c, 0.0, 1.0), 1.0);
    }`,
};

/** tone mapping lives on the renderer, so it is re-applied whenever the active shot changes */
export function applyToneMapping(gl: THREE.WebGLRenderer, post: PostParams): void {
  gl.setPixelRatio(1);
  gl.outputColorSpace = THREE.SRGBColorSpace;
  gl.toneMapping = TONE[post.toneMapping] ?? THREE.NoToneMapping;
  gl.toneMappingExposure = post.exposure;
  gl.shadowMap.enabled = true;
  gl.shadowMap.type = THREE.PCFSoftShadowMap;
}

/**
 * Scene (HDR, linear, MSAA x4) -> bloom -> tone map + sRGB -> grade.
 * Returns a composer; call composer.render() once per frame.
 */
export function makePipeline(
  gl: THREE.WebGLRenderer,
  scene: THREE.Scene,
  camera: THREE.Camera,
  width: number,
  height: number,
  post: PostParams,
): EffectComposer {
  applyToneMapping(gl, post);

  const target = new THREE.WebGLRenderTarget(width, height, { type: THREE.HalfFloatType, samples: 4 });
  const composer = new EffectComposer(gl, target);
  composer.setPixelRatio(1);
  composer.setSize(width, height);
  composer.addPass(new RenderPass(scene, camera));
  if (post.ao && post.ao.intensity > 0) {
    // The pass builds its sampling-noise texture from Math.random, which differs in every render tab. Feed it a
    // seeded generator while it is constructed so every tab gets the same texture.
    const realRandom = Math.random;
    let s = 0x2f6e2b1;
    Math.random = () => {
      s = (s + 0x6d2b79f5) | 0;
      let t = Math.imul(s ^ (s >>> 15), 1 | s);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    const ao = new GTAOPass(scene, camera, width, height);
    Math.random = realRandom;
    // The pass re-renders the scene with a normal material. Sprites, transparent objects and anything that does not
    // write depth (sky dome, glows, mist) must sit that out, or they occlude like solid walls.
    const hidden: THREE.Object3D[] = [];
    const pass = ao as unknown as { _overrideVisibility: () => void; _restoreVisibility: () => void };
    pass._overrideVisibility = () => {
      scene.traverse((o) => {
        const m = (o as THREE.Mesh).material as THREE.Material | THREE.Material[] | undefined;
        const mats = m ? (Array.isArray(m) ? m : [m]) : [];
        const skip = (o as THREE.Sprite).isSprite || (o as THREE.Points).isPoints || (o as THREE.Line).isLine || mats.some((x) => x.transparent || !x.depthWrite);
        if (skip && o.visible) { o.visible = false; hidden.push(o); }
      });
    };
    pass._restoreVisibility = () => { hidden.forEach((o) => (o.visible = true)); hidden.length = 0; };
    ao.updateGtaoMaterial({ radius: post.ao.radius, distanceExponent: 1, thickness: 1, scale: 1, samples: 16 });
    ao.blendIntensity = post.ao.intensity; const res = post.ao.res ?? 1; if (res !== 1) { const size = ao.setSize.bind(ao); ao.setSize = (w: number, h: number) => size(Math.round(w * res), Math.round(h * res)); }   // res 0.5: soft shadows worked out at half size, half the time
    composer.addPass(ao);
  }
  if (post.dof && post.dof.aperture > 0) {
    // blur grows with |1 - focus / distance|: things at the focus are sharp, the far background tends to `aperture`
    const dof = new BokehPass(scene, camera, { focus: 10, aperture: post.dof.aperture, maxblur: post.dof.maxblur ?? 0.012 });
    const m = dof.materialBokeh;
    m.fragmentShader = m.fragmentShader.replace("float factor = ( focus + viewZ );", "float dist = max(-viewZ, 0.001); float factor = (dist - focus) / dist;");
    m.needsUpdate = true;
    // sky dome, mist and particles do not write depth: hide them from the depth pass so they read as far away
    const render = dof.render.bind(dof), hidden: THREE.Object3D[] = [];
    dof.render = (r: THREE.WebGLRenderer, w: THREE.WebGLRenderTarget, rb: THREE.WebGLRenderTarget, ...rest: unknown[]) => {
      scene.traverse((o) => {
        const mm = (o as THREE.Mesh).material as THREE.Material | THREE.Material[] | undefined, mats = mm ? (Array.isArray(mm) ? mm : [mm]) : [];
        const skip = (o as THREE.Sprite).isSprite || (o as THREE.Points).isPoints || (o as THREE.Line).isLine || mats.some((x) => !x.depthWrite);
        if (skip && o.visible) { o.visible = false; hidden.push(o); }
      });
      // hidden objects must still draw in the colour pass, which already happened (readBuffer); only the depth render follows
      (render as any)(r, w, rb, ...rest);
      hidden.forEach((o) => (o.visible = true)); hidden.length = 0;
    };
    composer.addPass(dof);
    (composer as unknown as { dof: BokehPass }).dof = dof;
  }
  if (post.bloom.strength > 0) {
    composer.addPass(
      new UnrealBloomPass(new THREE.Vector2(width, height), post.bloom.strength, post.bloom.radius, post.bloom.threshold),
    );
  }
  composer.addPass(new OutputPass());
  const grade = new ShaderPass(GradeShader);
  grade.uniforms.uSaturation.value = post.grade.saturation;
  grade.uniforms.uContrast.value = post.grade.contrast;
  grade.uniforms.uLift.value.set(...post.grade.lift);
  grade.uniforms.uGain.value.set(...post.grade.gain);
  grade.uniforms.uGamma.value = post.grade.gamma;
  grade.uniforms.uVignette.value = post.grade.vignette;
  grade.uniforms.uShoulder.value = post.grade.shoulder ?? 1;
  composer.addPass(grade);
  return composer;
}
