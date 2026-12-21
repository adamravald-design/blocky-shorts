// Animation clips as keyframe data (degrees, frames at 30 fps) and a seekable evaluator.
// Conventions: shoulderPitch 0 = arm down, 90 = forward, 180 = up; shoulderRoll 0 = against body, 90 = straight out;
// hipPitch + = leg forward; headYaw + = to the left of the character; headPitch + = down; torsoPitch + = lean forward.
// Timings measured on the reference (reconstruction report D, section 8); rig-space angles are estimates.
import { evalTrack, Key } from "../core/ease";
import { Registry } from "../core/registry";

export type Pose = Record<string, number>;
export type Clip = { loop?: boolean; period?: number; tracks: Record<string, Key[]> };

export const clips = new Registry<Clip>("clip");
const both = (name: string, keys: Key[]) => ({ ["L." + name]: keys, ["R." + name]: keys });

clips.add("rest", { tracks: {} });
clips.add("shrugOut", { tracks: both("shoulderRoll", [{ f: 0, v: 0 }, { f: 2, v: 40, ease: "backOut" }, { f: 3, v: 42 }, { f: 15, v: 35, ease: "settle" }]) });
clips.add("wave", {
  tracks: {
    "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 165, ease: "snap" }, { f: 26, v: 165 }, { f: 28, v: 0, ease: "snap" }],
    "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 72, ease: "snap" }, { f: 8.75, v: 24, ease: "sine" }, { f: 14.5, v: 72, ease: "sine" }, { f: 20.25, v: 24, ease: "sine" }, { f: 26, v: 72, ease: "sine" }, { f: 28, v: 0, ease: "snap" }],
  },
});
// the same wave with the left hand (wave with the arm away from a neighbour: collide.ts flags a raised arm reaching into someone)
clips.add("waveL", { tracks: Object.fromEntries(Object.entries(clips.get("wave").tracks).map(([k, v]) => [k.replace(/^R\./, "L."), v])) });
clips.add("handUpQuick", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 2, v: 120, ease: "snap" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 2, v: 15, ease: "snap" }] } });
clips.add("pointUp", {
  tracks: {
    "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 2, v: 135, ease: "snap" }, { f: 3, v: 145, ease: "backOut" }, { f: 5, v: 140 }, { f: 18, v: 140 }, { f: 20, v: 0, ease: "snap" }],
    "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 20, ease: "snap" }, { f: 18, v: 20 }, { f: 20, v: 0, ease: "snap" }],
  },
});
clips.add("armsUp", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 2, v: 160, ease: "backOut" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 2, v: 20, ease: "snap" }]) } });
clips.add("castForward", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 7, v: 95, ease: "snap" }, { f: 9, v: 90 }], torsoPitch: [{ f: 0, v: 0 }, { f: 9, v: 0 }, { f: 11, v: -10, ease: "snap" }] } });
clips.add("castUpBoth", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 4, v: 150, ease: "snap" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 4, v: 25, ease: "snap" }]) } });
clips.add("reachForward", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 62, ease: "snap" }] } }); // arm held forward and down, as in S24
// acting poses for close-ups (owner's reference, 2026-12-20): hold an object out with both hands, look down at it, bend to pick up
clips.add("holdOut", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 5, v: 50, ease: "backOut" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 5, v: -12, ease: "smooth" }]) } });
clips.add("inspect", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 6, v: 70, ease: "smooth" }]), headPitch: [{ f: 0, v: 0 }, { f: 8, v: 14, ease: "smooth" }], torsoPitch: [{ f: 0, v: 0 }, { f: 8, v: 6, ease: "smooth" }] } });
clips.add("bendPick", { tracks: { torsoPitch: [{ f: 0, v: 0 }, { f: 9, v: 32, ease: "smooth" }], "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 9, v: 55, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 9, v: 12, ease: "smooth" }] } });
// OPENING (owner, 2026-12-20): every video starts with the character dropping out of the sky into the scene.
// Body falls 40 studs in 16 frames (gravity curve), arms flail overhead, then a crouch-and-spring landing; settles by f30.
clips.add("skyFall", {
  tracks: {
    rootY: [{ f: 0, v: 40 }, { f: 16, v: 0, ease: "easeInQuad" }, { f: 19, v: -0.35, ease: "easeOutQuad" }, { f: 26, v: 0, ease: "backOut" }],
    torsoPitch: [{ f: 0, v: -8 }, { f: 16, v: -4 }, { f: 18, v: 22, ease: "easeOutQuad" }, { f: 28, v: 0, ease: "settle" }],
    headPitch: [{ f: 0, v: -22 }, { f: 16, v: -10 }, { f: 18, v: 12, ease: "easeOutQuad" }, { f: 28, v: 0, ease: "smooth" }],
    "L.shoulderPitch": [{ f: 0, v: 150 }, { f: 4, v: 175, ease: "sine" }, { f: 8, v: 145, ease: "sine" }, { f: 12, v: 175, ease: "sine" }, { f: 16, v: 160, ease: "sine" }, { f: 19, v: 40, ease: "easeOutQuad" }, { f: 30, v: 0, ease: "smooth" }],
    "R.shoulderPitch": [{ f: 0, v: 175 }, { f: 4, v: 145, ease: "sine" }, { f: 8, v: 175, ease: "sine" }, { f: 12, v: 145, ease: "sine" }, { f: 16, v: 160, ease: "sine" }, { f: 19, v: 40, ease: "easeOutQuad" }, { f: 30, v: 0, ease: "smooth" }],
    ...both("shoulderRoll", [{ f: 0, v: 35 }, { f: 16, v: 35 }, { f: 19, v: 70, ease: "easeOutQuad" }, { f: 30, v: 0, ease: "smooth" }]),
    ...both("hipPitch", [{ f: 0, v: 0 }, { f: 5, v: 18, ease: "sine" }, { f: 10, v: -10, ease: "sine" }, { f: 16, v: 0, ease: "sine" }]),
  },
});
// SKYDIVE (owner, 2026-12-20, v3): a 2 s hook. Falls 480 studs at terminal speed (~9.6 studs/frame) FACE DOWN, the camera above filming his back,
// flailing like a real falling person (arms spread and flapping out of phase, legs kicking up and down, head wobble, body rocking),
// flips upright f38-47 and slams down at f50 (crouch + spring), settled by f64.
{
  const LAND = 50, H = 480, FLIP0 = 38, FLIP1 = 47;
  const osc = (f0: number, f1: number, period: number, a: number, b: number, phase = 0, tail?: Key[]) => {
    const k: Key[] = [];
    for (let f = f0, i = 0; f <= f1; f += period / 2, i++) k.push({ f, v: (i + phase) % 2 ? b : a, ...(i ? { ease: "sine" } : {}) });
    return tail ? [...k, ...tail] : k;
  };
  const armTail: Key[] = [{ f: LAND + 3, v: 40, ease: "easeOutQuad" }, { f: LAND + 14, v: 0, ease: "smooth" }];
  clips.add("skyDive", {
    tracks: {
      rootY: [{ f: 0, v: H }, { f: LAND, v: 0, ease: "linear" }, { f: LAND + 3, v: -0.35, ease: "easeOutQuad" }, { f: LAND + 10, v: 0, ease: "backOut" }],
      torsoPitch: [...osc(0, 37, 9, 86, 74), { f: FLIP0, v: 80 }, { f: FLIP1, v: -6, ease: "easeInOutQuad" }, { f: LAND + 2, v: 22, ease: "easeOutQuad" }, { f: LAND + 12, v: 0, ease: "settle" }],
      headRoll: [...osc(0, 37, 7, -9, 9), { f: FLIP1, v: 0, ease: "smooth" }],
      headPitch: [...osc(0, 37, 11, -28, -12), { f: FLIP1, v: -12, ease: "smooth" }, { f: LAND + 2, v: 12, ease: "easeOutQuad" }, { f: LAND + 12, v: 0, ease: "smooth" }],
      "L.shoulderPitch": osc(0, 44, 8, 95, 165, 0, armTail),
      "R.shoulderPitch": osc(0, 44, 8, 95, 165, 1, armTail),
      "L.shoulderRoll": osc(0, 44, 6, 55, 100, 1, [{ f: LAND + 3, v: 70, ease: "easeOutQuad" }, { f: LAND + 14, v: 0, ease: "smooth" }]),
      "R.shoulderRoll": osc(0, 44, 6, 55, 100, 0, [{ f: LAND + 3, v: 70, ease: "easeOutQuad" }, { f: LAND + 14, v: 0, ease: "smooth" }]),
      "L.hipPitch": osc(0, 40, 7, -35, 20, 0, [{ f: FLIP1, v: 10, ease: "smooth" }, { f: LAND, v: 0, ease: "smooth" }]),
      "R.hipPitch": osc(0, 40, 7, -35, 20, 1, [{ f: FLIP1, v: 10, ease: "smooth" }, { f: LAND, v: 0, ease: "smooth" }]),
    },
  });
}
// SKYDIVE FACEPLANT (owner, 2026-12-21: "make the character faceplant ... like an actual character falling and hitting the ground"):
// the same face-down flailing fall, but no flip: he slams in FLAT on his face at LAND (body sinks, bounces, heels flick up, arms
// splay), lies there groaning ("oh SH-" + bleep, "uuugh": head rolls in the sand, a leg twitch), pops his chest and face up on
// "oh!" (LIFT), then stiffly gets up (UP .. UP+16) as the narration starts ("Did you know that ..."). Lying: torsoPitch 90 about
// his feet, so his head lands ~4.6 studs in front of the spot. LAND / LIFT / UP come from sfx/klerk_intro.json
// (scripts/make_intro_voice.py), so the body always matches the intro voice.
import INTRO from "../../../sfx/klerk_intro.json";
{
  const LAND = INTRO.land, LIFT = INTRO.lift, UP = INTRO.up, H = 480, LIE = 0.55, FL = LAND - 4;
  const osc = (f0: number, f1: number, period: number, a: number, b: number, phase = 0, tail?: Key[]) => {
    const k: Key[] = [];
    for (let f = f0, i = 0; f <= f1; f += period / 2, i++) k.push({ f, v: (i + phase) % 2 ? b : a, ...(i ? { ease: "sine" } : {}) });
    return tail ? [...k, ...tail] : k;
  };
  const up = (keys: Key[], f0 = UP, f1 = UP + 16): Key[] => [...keys, { f: f0, v: keys[keys.length - 1].v }, { f: f1, v: 0, ease: "easeInOutQuad" }];
  const wig = (f0: number, f1: number, step: number, a: number, b: number): Key[] => {     // slow pain wiggle while he lies there
    const k: Key[] = [];
    for (let f = f0, i = 0; f <= f1; f += step, i++) k.push({ f, v: i % 2 ? b : a, ease: "smooth" });
    return k;
  };
  const arms = (phase: number): Key[] => up(osc(0, FL, 8, 95, 165, phase, [{ f: LAND, v: 10, ease: "easeInQuad" }, { f: LIFT, v: 10 }, { f: LIFT + 7, v: 66, ease: "backOut" }]));
  const roll = (phase: number): Key[] => up(osc(0, FL, 6, 55, 100, phase, [{ f: LAND, v: 42, ease: "easeInQuad" }, { f: LAND + 5, v: 55, ease: "easeOutQuad" },
    { f: LAND + 10, v: 40, ease: "settle" }, { f: LIFT, v: 40 }, { f: LIFT + 7, v: 14, ease: "smooth" }]));
  clips.add("skyDivePlant", {
    tracks: {
      rootY: up([{ f: 0, v: H }, { f: LAND, v: LIE, ease: "linear" }, { f: LAND + 2, v: 0.36, ease: "easeOutQuad" }, { f: LAND + 5, v: 0.78, ease: "easeOutQuad" },
        { f: LAND + 9, v: LIE, ease: "easeInQuad" }, { f: LIFT + 1, v: LIE }, { f: LIFT + 7, v: 0.5, ease: "smooth" }]),
      torsoPitch: [...osc(0, FL, 9, 86, 74), { f: LAND, v: 90, ease: "easeInQuad" }, { f: LAND + 2, v: 94, ease: "easeOutQuad" }, { f: LAND + 5, v: 87, ease: "easeOutQuad" },
        { f: LAND + 9, v: 90, ease: "settle" }, { f: LIFT, v: 90 }, { f: LIFT + 7, v: 70, ease: "backOut" }, { f: UP, v: 72 },
        { f: UP + 14, v: -6, ease: "easeInOutQuad" }, { f: UP + 22, v: 0, ease: "settle" }],
      headPitch: up([...osc(0, FL, 11, -28, -12), { f: LAND, v: 0, ease: "easeOutQuad" }, ...wig(LAND + 10, LIFT - 6, 5, 4, -3), { f: LIFT, v: 0, ease: "smooth" },
        { f: LIFT + 7, v: -38, ease: "backOut" }], UP, UP + 14),
      headRoll: up([...osc(0, FL, 7, -9, 9), { f: LAND, v: 0, ease: "smooth" }, ...wig(LAND + 26, LIFT - 8, 9, 10, -10), { f: LIFT, v: 0, ease: "smooth" }], UP, UP + 12),
      "L.shoulderPitch": arms(0), "R.shoulderPitch": arms(1),
      "L.shoulderRoll": roll(1), "R.shoulderRoll": roll(0),
      "L.hipPitch": up(osc(0, FL, 7, -35, 20, 0, [{ f: LAND, v: -34, ease: "easeOutQuad" }, { f: LAND + 6, v: -8, ease: "easeInQuad" }, { f: LAND + 10, v: 0, ease: "settle" }])),
      "R.hipPitch": up(osc(0, FL, 7, -35, 20, 1, [{ f: LAND, v: -26, ease: "easeOutQuad" }, { f: LAND + 6, v: -6, ease: "easeInQuad" }, { f: LAND + 10, v: 0, ease: "settle" },
        { f: LAND + 16, v: 0 }, { f: LAND + 18, v: -20, ease: "easeOutQuad" }, { f: LAND + 21, v: 0, ease: "easeInQuad" },
        { f: LIFT - 22, v: 0 }, { f: LIFT - 20, v: -14, ease: "easeOutQuad" }, { f: LIFT - 17, v: 0, ease: "easeInQuad" }])),
    },
  });
}
// ---------------------------------------------------------------- ACTION KIT (reference 2, "The best katana?")
// Anime keyframing: 2-4 frames of anticipation, a 1-frame strike (motion blur smears it), a small overshoot, then a HELD
// exaggerated follow-through pose with a strong line of action. Strike frame = f4 for slashDown/slashSide/hammerHit.
const hold = (v: number, f: number): Key => ({ f, v });
clips.add("stance", { tracks: {   // ready stance: low, wide, right hand on the hilt at the left hip
  "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 5, v: 38, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: -32, ease: "smooth" }],
  "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 5, v: 30, ease: "smooth" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: -28, ease: "smooth" }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 5, v: 10, ease: "smooth" }], rootY: [{ f: 0, v: 0 }, { f: 5, v: -0.45, ease: "smooth" }],
  "L.hipPitch": [{ f: 0, v: 0 }, { f: 5, v: 26, ease: "smooth" }], "R.hipPitch": [{ f: 0, v: 0 }, { f: 5, v: -22, ease: "smooth" }],
} });
clips.add("slashDown", { tracks: {   // overhead diagonal cut: wind up behind the head, 1-frame strike down and across, deep lunge hold
  "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 205, ease: "smooth" }, { f: 4, v: 52, ease: "linear" }, { f: 6, v: 58, ease: "backOut" }],
  "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 22, ease: "smooth" }, { f: 4, v: -18, ease: "linear" }, hold(-18, 6)],
  "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 30, ease: "smooth" }, { f: 4, v: 70, ease: "linear" }, { f: 7, v: 64, ease: "settle" }],
  "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 30, ease: "smooth" }, { f: 4, v: 78, ease: "linear" }, { f: 7, v: 72, ease: "settle" }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 3, v: -10, ease: "smooth" }, { f: 4, v: 26, ease: "linear" }, { f: 7, v: 22, ease: "settle" }],
  headPitch: [{ f: 0, v: 0 }, { f: 3, v: -8, ease: "smooth" }, { f: 4, v: 6, ease: "linear" }],
  rootY: [{ f: 0, v: 0 }, { f: 3, v: -0.15, ease: "smooth" }, { f: 4, v: -0.8, ease: "linear" }, { f: 7, v: -0.72, ease: "settle" }],
  "L.hipPitch": [{ f: 0, v: 0 }, { f: 3, v: 12, ease: "smooth" }, { f: 4, v: 40, ease: "linear" }],
  "R.hipPitch": [{ f: 0, v: 0 }, { f: 3, v: -8, ease: "smooth" }, { f: 4, v: -34, ease: "linear" }],
} });
clips.add("slashSide", { tracks: {   // horizontal pull-cut: arm cocked out to the right, 1-frame sweep across the body, lunge hold
  "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 92, ease: "smooth" }, { f: 4, v: 84, ease: "linear" }],
  "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 105, ease: "smooth" }, { f: 4, v: -58, ease: "linear" }, { f: 6, v: -50, ease: "backOut" }],
  "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 20, ease: "smooth" }, { f: 4, v: 55, ease: "linear" }],
  "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: 20, ease: "smooth" }, { f: 4, v: 80, ease: "linear" }],
  torsoPitch: [{ f: 0, v: 0 }, { f: 3, v: -4, ease: "smooth" }, { f: 4, v: 18, ease: "linear" }, { f: 7, v: 15, ease: "settle" }],
  rootY: [{ f: 0, v: 0 }, { f: 3, v: -0.2, ease: "smooth" }, { f: 4, v: -0.7, ease: "linear" }],
  "L.hipPitch": [{ f: 0, v: 0 }, { f: 4, v: 36, ease: "linear" }], "R.hipPitch": [{ f: 0, v: 0 }, { f: 4, v: -30, ease: "linear" }],
} });
clips.add("jammed", { tracks: {      // the blade sticks: arms lock and buzz for 12 frames, then the hands rebound
  "R.shoulderPitch": [hold(58, 0), { f: 1, v: 64 }, { f: 2, v: 54 }, { f: 3, v: 63 }, { f: 4, v: 55 }, { f: 5, v: 62 }, { f: 6, v: 56 }, { f: 8, v: 60 }, { f: 12, v: 58 }, { f: 15, v: 96, ease: "backOut" }],
  "L.shoulderPitch": [hold(58, 0), { f: 1, v: 63 }, { f: 2, v: 55 }, { f: 3, v: 62 }, { f: 4, v: 56 }, { f: 6, v: 60 }, { f: 12, v: 58 }, { f: 15, v: 92, ease: "backOut" }],
  ...both("shoulderRoll", [hold(-12, 0)]),
  torsoPitch: [hold(22, 0), { f: 12, v: 20 }, { f: 15, v: -8, ease: "backOut" }],
  rootY: [hold(-0.6, 0), { f: 15, v: -0.2, ease: "smooth" }],
} });
clips.add("hammerHit", { tracks: {   // two-handed overhead blow: wind-up, 1-frame slam at f4, arms vibrate on the anvil
  ...both("shoulderPitch", [{ f: 0, v: 40 }, { f: 3, v: 188, ease: "smooth" }, { f: 4, v: 68, ease: "linear" }, { f: 5, v: 74 }, { f: 6, v: 66 }, { f: 7, v: 71 }, { f: 9, v: 68 }]),
  ...both("shoulderRoll", [{ f: 0, v: -10 }, { f: 4, v: -18, ease: "linear" }]),
  torsoPitch: [{ f: 0, v: 4 }, { f: 3, v: -12, ease: "smooth" }, { f: 4, v: 22, ease: "linear" }, { f: 9, v: 18, ease: "settle" }],
  rootY: [{ f: 0, v: 0 }, { f: 3, v: 0.1, ease: "smooth" }, { f: 4, v: -0.45, ease: "linear" }, { f: 9, v: -0.3, ease: "settle" }],
} });
clips.add("hammerLoop", { loop: true, period: 15, tracks: {   // the same blow, repeated (montage, background smiths)
  ...both("shoulderPitch", [{ f: 0, v: 70 }, { f: 9, v: 188, ease: "smooth" }, { f: 10, v: 68, ease: "linear" }, { f: 11, v: 74 }, { f: 12, v: 66 }, { f: 15, v: 70 }]),
  torsoPitch: [{ f: 0, v: 18 }, { f: 9, v: -12, ease: "smooth" }, { f: 10, v: 22, ease: "linear" }, { f: 15, v: 18 }],
} });
clips.add("gasp", { tracks: {        // surprise: a little hop back, open hands up, head back
  ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 62, ease: "backOut" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 3, v: 48, ease: "backOut" }]),
  torsoPitch: [{ f: 0, v: 0 }, { f: 3, v: -14, ease: "backOut" }], headPitch: [{ f: 0, v: 0 }, { f: 3, v: -10, ease: "backOut" }],
  rootY: [{ f: 0, v: 0 }, { f: 2, v: 0.45, ease: "easeOutQuad" }, { f: 5, v: 0, ease: "easeInQuad" }],
} });
clips.add("headGrab", { loop: true, period: 4, tracks: {   // panic: both hands on the head, shaking
  ...both("shoulderPitch", [{ f: 0, v: 158 }, { f: 2, v: 152 }, { f: 4, v: 158 }]), ...both("shoulderRoll", [{ f: 0, v: -24 }]),
  torsoPitch: [{ f: 0, v: 4 }, { f: 2, v: 7 }, { f: 4, v: 4 }], rootY: [{ f: 0, v: 0 }, { f: 2, v: 0.06 }, { f: 4, v: 0 }],
} });
clips.add("laughLoop", { loop: true, period: 10, tracks: {   // laughing: hands on the belly, body bouncing, head thrown back
  ...both("shoulderPitch", [{ f: 0, v: 32 }, { f: 5, v: 38, ease: "sine" }, { f: 10, v: 32, ease: "sine" }]), ...both("shoulderRoll", [{ f: 0, v: -28 }]),
  torsoPitch: [{ f: 0, v: 2 }, { f: 5, v: 12, ease: "sine" }, { f: 10, v: 2, ease: "sine" }], headPitch: [{ f: 0, v: -14 }, { f: 5, v: -4, ease: "sine" }, { f: 10, v: -14, ease: "sine" }],
  rootY: [{ f: 0, v: 0 }, { f: 5, v: 0.14, ease: "sine" }, { f: 10, v: 0, ease: "sine" }],
} });
clips.add("point", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 96, ease: "snap" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 3, v: -6, ease: "snap" }], torsoPitch: [{ f: 0, v: 0 }, { f: 3, v: 6, ease: "snap" }] } });
clips.add("nod", { tracks: { headPitch: [{ f: 0, v: 0 }, { f: 4, v: 16, ease: "smooth" }, { f: 8, v: 0, ease: "smooth" }, { f: 12, v: 12, ease: "smooth" }, { f: 16, v: 0, ease: "smooth" }] } });
clips.add("thinkChin", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 6, v: 128, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: -42, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: 6, ease: "smooth" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 6, v: 40, ease: "smooth" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: -38, ease: "smooth" }] } });
clips.add("yankLoop", { loop: true, period: 8, tracks: {    // pulling a stuck blade: leaning back hard, braced foot, jerks
  ...both("shoulderPitch", [{ f: 0, v: 72 }, { f: 3, v: 80, ease: "easeOutQuad" }, { f: 8, v: 72, ease: "smooth" }]), ...both("shoulderRoll", [{ f: 0, v: -14 }]),
  torsoPitch: [{ f: 0, v: -20 }, { f: 3, v: -26, ease: "easeOutQuad" }, { f: 8, v: -20, ease: "smooth" }], rootY: [{ f: 0, v: -0.4 }],
  "L.hipPitch": [{ f: 0, v: 32 }], "R.hipPitch": [{ f: 0, v: -10 }],
} });
clips.add("dropArms", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 45 }, { f: 3, v: 0, ease: "easeInQuad" }]), ...both("shoulderRoll", [{ f: 0, v: -10 }, { f: 3, v: 4 }]) } });
clips.add("presentPlate", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 14, v: 80, ease: "smooth" }] } });
clips.add("cheerLoop", {
  loop: true, period: 12,
  tracks: {
    "L.shoulderPitch": [{ f: 0, v: 150 }, { f: 6, v: 175, ease: "sine" }, { f: 12, v: 150, ease: "sine" }],
    "R.shoulderPitch": [{ f: 0, v: 175 }, { f: 6, v: 150, ease: "sine" }, { f: 12, v: 175, ease: "sine" }],
    ...both("shoulderRoll", [{ f: 0, v: 20 }]),
    rootY: [{ f: 0, v: 0 }, { f: 3, v: 0.15, ease: "sine" }, { f: 6, v: 0, ease: "sine" }, { f: 9, v: 0.15, ease: "sine" }, { f: 12, v: 0, ease: "sine" }],
  },
});
clips.add("walk", {
  loop: true, period: 20,
  tracks: {
    "L.shoulderPitch": [{ f: 0, v: -30 }, { f: 10, v: 30, ease: "sine" }, { f: 20, v: -30, ease: "sine" }],
    "R.shoulderPitch": [{ f: 0, v: 30 }, { f: 10, v: -30, ease: "sine" }, { f: 20, v: 30, ease: "sine" }],
    "L.hipPitch": [{ f: 0, v: 35 }, { f: 10, v: -35, ease: "sine" }, { f: 20, v: 35, ease: "sine" }],
    "R.hipPitch": [{ f: 0, v: -35 }, { f: 10, v: 35, ease: "sine" }, { f: 20, v: -35, ease: "sine" }],
  },
});
clips.add("runLeaning", {
  loop: true, period: 14,
  tracks: {
    torsoPitch: [{ f: 0, v: 28 }], ...both("shoulderPitch", [{ f: 0, v: -40 }]), headPitch: [{ f: 0, v: -25 }],
    "L.hipPitch": [{ f: 0, v: 55 }, { f: 7, v: -55, ease: "sine" }, { f: 14, v: 55, ease: "sine" }],
    "R.hipPitch": [{ f: 0, v: -55 }, { f: 7, v: 55, ease: "sine" }, { f: 14, v: -55, ease: "sine" }],
  },
});

/** pose of a clip at local frame f (frames since the clip started). Pure and seekable. */
export const evalClip = (id: string, f: number): Pose => {
  const c = clips.get(id);
  const lf = c.loop && c.period ? ((f % c.period) + c.period) % c.period : f;
  const pose: Pose = {};
  for (const [name, keys] of Object.entries(c.tracks)) pose[name] = evalTrack(keys, lf);
  return pose;
};
