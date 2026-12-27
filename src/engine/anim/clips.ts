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
clips.add("reachForwardL", { tracks: { "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 3, v: 70, ease: "snap" }] } }); // the same with the left arm: a handle on his left side
clips.add("holdHandleL", { tracks: { "L.shoulderPitch": [{ f: 0, v: 70 }] } }); // keeps holding while the legs change: no dip between two clips
clips.add("holdReachR", { tracks: { "R.shoulderPitch": [{ f: 0, v: 62 }] } });
clips.add("pushArms", { tracks: { "R.shoulderPitch": [{ f: 0, v: 78 }], "L.shoulderPitch": [{ f: 0, v: 78 }] } }); // both hands on something heavy (add runLeaning first: this one keeps the legs)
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
// slap a strip of tape across something at head height: hand up at one side, slap (f4), then pull it across. tapeL = the other hand
clips.add("tapeR", { tracks: {
  "R.shoulderPitch": [{ f: 0, v: 90 }, { f: 3, v: 158, ease: "smooth" }, { f: 4, v: 112, ease: "linear" }, { f: 8, v: 104, ease: "smooth" }],
  "R.shoulderRoll": [{ f: 0, v: 10 }, { f: 3, v: 46, ease: "smooth" }, { f: 4, v: 34, ease: "linear" }, { f: 8, v: -30, ease: "smooth" }],
  "L.shoulderPitch": [{ f: 0, v: 90 }, { f: 4, v: 74, ease: "smooth" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 12, ease: "smooth" }],
  torsoPitch: [{ f: 0, v: 4 }, { f: 3, v: -7, ease: "smooth" }, { f: 4, v: 13, ease: "linear" }, { f: 8, v: 8, ease: "settle" }],
  headPitch: [{ f: 0, v: -4 }, { f: 4, v: -8, ease: "smooth" }],
} });
clips.add("tapeL", { tracks: Object.fromEntries(Object.entries(clips.get("tapeR").tracks).map(([k, v]) => [k.startsWith("R.") ? "L." + k.slice(2) : k.startsWith("L.") ? "R." + k.slice(2) : k, v])) });
// back to standing straight, feet together, whatever the clip before was doing (a run stops mid-stride)
clips.add("standStill", { tracks: { "L.hipPitch": [{ f: 0, v: 0 }], "R.hipPitch": [{ f: 0, v: 0 }], torsoPitch: [{ f: 0, v: 0 }], headPitch: [{ f: 0, v: 0 }], "L.shoulderPitch": [{ f: 0, v: 0 }], "R.shoulderPitch": [{ f: 0, v: 0 }] } });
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
clips.add("gaspFromShrug", { tracks: {   // gasp straight out of shrugOut: the arms start out at the sides (gasp itself starts with them down: a one-frame dip)
  ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 3, v: 62, ease: "backOut" }]), ...both("shoulderRoll", [{ f: 0, v: 35 }, { f: 3, v: 48, ease: "backOut" }]),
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

// ---------------------------------------------------------------- BIG BODY ACTIONS (2026-12-22). rootZ = travel along the way the character
// faces (its shadow follows). Turning over happens round the middle of the body (C studs above the feet), not round the feet.
const C = 2.9;
/** the root offset that puts the body's middle at height y and distance z when it is turned th degrees forward */
const about = (th: number, y: number, z: number) => ({ torsoPitch: th, rootY: y - C * Math.cos((th * Math.PI) / 180), rootZ: z - C * Math.sin((th * Math.PI) / 180) });
/** a clip sampled from a function, one key per frame */
const bake = (n: number, fn: (f: number) => Pose, loop = false): Clip => {
  const tracks: Record<string, Key[]> = {};
  for (let f = 0; f <= n; f++) for (const [k, v] of Object.entries(fn(f))) (tracks[k] ??= []).push({ f, v });
  return loop ? { loop, period: n, tracks } : { tracks };
};
const ramp = (a: number, b: number, f: number) => { const t = Math.min(1, Math.max(0, (f - a) / (b - a))); return t * t * (3 - 2 * t); };
const mixp = (a: number, b: number, t: number) => a + (b - a) * t;
const pair = (name: string, l: number, r = l) => ({ ["L." + name]: l, ["R." + name]: r });

// hit and thrown backward: folds round the blow, flies on an arc with loose limbs, lands on the back on frame 20, bounces, skids, lies there dazed
clips.add("thrownBack", bake(60, (f) => {
  const t = Math.min(1, Math.max(0, (f - 2) / 18)), hit = ramp(0, 2, f) * (1 - ramp(2, 7, f)), hop = f > 20 && f < 28 ? 0.7 * Math.sin((Math.PI * (f - 20)) / 8) : 0;
  const th = mixp(0, -90, Math.pow(t, 0.8)) + 24 * hit + (f > 20 ? 5 * Math.sin((f - 20) * 0.8) * Math.exp(-(f - 20) / 6) : 0);
  const z = -11 * t - 2.6 * (1 - Math.exp(-Math.max(0, f - 20) / 6)), y = mixp(C, 0.52, t * t) + 2.4 * 4 * t * (1 - t) + hop, limp = ramp(20, 28, f), wag = Math.sin(f * 0.9) * (1 - limp);
  return { ...about(th, y, z), ...pair("shoulderPitch", mixp(95 + 28 * wag, 158, limp), mixp(105 - 30 * wag, 34, limp)), ...pair("shoulderRoll", 26 + 30 * limp),
    ...pair("hipPitch", mixp(48 + 22 * wag, 4, limp), mixp(36 - 24 * wag, 20 * (1 - ramp(26, 34, f)), limp)), headPitch: mixp(30, -4, limp) + (f > 34 ? 10 * ramp(34, 40, f) : 0), headRoll: f > 30 ? 9 * Math.sin((f - 30) * 0.45) : 0 };
}));
// back on the feet from lying on the back (start it after thrownBack; the character stays where it landed)
clips.add("getUp", bake(20, (f) => {
  const t = ramp(0, 14, f), th = mixp(-90, 0, t), z0 = -13.6;
  return { ...about(th, mixp(0.52, C, t) + 0.15 * Math.sin(Math.PI * ramp(12, 20, f)), z0), ...pair("shoulderPitch", mixp(150, 0, ramp(4, 16, f)), mixp(34, 0, ramp(4, 16, f)) - 40 * Math.sin(Math.PI * ramp(0, 10, f))), ...pair("shoulderRoll", mixp(56, 0, t)),
    ...pair("hipPitch", 70 * Math.sin(Math.PI * ramp(0, 15, f)), 40 * Math.sin(Math.PI * ramp(2, 16, f))), headPitch: 14 * Math.sin(Math.PI * t), headRoll: 0 };
}));
// a dive into a forward roll: 3 frames of crouch, over on frames 3-15, up again by 22; travels 8.5 studs the way the character faces
clips.add("dodgeRoll", bake(24, (f) => {
  const pre = ramp(0, 3, f), t = Math.min(1, Math.max(0, (f - 3) / 12)), th = 26 * pre * (1 - t) + 360 * t, tuck = Math.sin(Math.PI * Math.min(1, t * 1.02)), up = ramp(14, 22, f);
  return { ...about(th, C - 0.35 * pre * (1 - up) - 0.85 * tuck + 0.5 * Math.sin(Math.PI * Math.min(1, t * 2)) * (t < 0.5 ? 1 : 0), 8.5 * Math.pow(t, 0.9) + 0.2 * up), ...pair("shoulderPitch", (60 * pre + 70 * tuck) * (1 - up)), ...pair("shoulderRoll", 8 * tuck),
    ...pair("hipPitch", 118 * tuck + 24 * (1 - t) * pre + 26 * t * (1 - up), 112 * tuck - 18 * (1 - t) * pre - 14 * t * (1 - up)), headPitch: 38 * tuck };
}));
// hand over hand up a ladder, rope or pole in front of the character. With "rise" on the actor one loop covers 2.4 studs
clips.add("climb", bake(20, (f) => {
  const a = Math.sin((f / 20) * Math.PI * 2), b = Math.cos((f / 20) * Math.PI * 2);
  return { torsoPitch: 7, ...pair("shoulderPitch", 142 + 30 * a, 142 - 30 * a), ...pair("shoulderRoll", -6), ...pair("hipPitch", 34 - 30 * a, 34 + 30 * a), headPitch: -20, headRoll: 3 * a, rootY: 0.12 * Math.abs(b), rootZ: 0 };
}, true));
clips.add("slide", bake(10, (f) => ({ torsoPitch: 4, ...pair("shoulderPitch", 150, 138), ...pair("shoulderRoll", -8), ...pair("hipPitch", 40, 28), headPitch: 14 + 2 * Math.sin((f / 10) * Math.PI * 2) }), true));   // down a pole or rope
// eating: scoop low, up to the mouth, chew. Pair with prop "bread" or "mug"
clips.add("eat", bake(30, (f) => {
  const up = ramp(4, 11, f) * (1 - ramp(17, 24, f)), chew = f > 14 ? Math.sin(f * 1.7) * 2.5 : 0;
  return { "R.shoulderPitch": 38 + 72 * up, "R.shoulderRoll": -26 * up - 6, "L.shoulderPitch": 32, "L.shoulderRoll": -10, headPitch: 6 + 8 * up + chew, torsoPitch: 3 + 5 * up };
}, true));
// low spirits, fear, effort
clips.add("slump", bake(60, (f) => ({ torsoPitch: 15 + 1.5 * Math.sin((f / 60) * Math.PI * 2), headPitch: 24 + 2 * Math.sin((f / 60) * Math.PI * 2), ...pair("shoulderPitch", 14), ...pair("shoulderRoll", 2), rootY: -0.06 }), true));
clips.add("sadStand", bake(60, (f) => ({ torsoPitch: 5 + 1.2 * Math.sin((f / 60) * Math.PI * 2), headPitch: 3 + 1.5 * Math.sin((f / 60) * Math.PI * 2), headRoll: 5, ...pair("shoulderPitch", 9), ...pair("shoulderRoll", 1), rootY: -0.06 }), true));   // sad, but the face stays in the picture (slump hides it under the hair)
clips.add("tremble", bake(4, (f) => ({ torsoPitch: -4 + (f % 2 ? 1.2 : 0), headRoll: f % 2 ? 1.6 : -1.6, ...pair("shoulderPitch", 58 + (f % 2 ? 4 : 0), 60 - (f % 2 ? 4 : 0)), ...pair("shoulderRoll", -22), ...pair("hipPitch", 4, -4) }), true));
clips.add("carry", bake(20, (f) => ({ torsoPitch: -7 + Math.sin((f / 10) * Math.PI * 2), ...pair("shoulderPitch", 66 + 2 * Math.sin((f / 10) * Math.PI * 2)), ...pair("shoulderRoll", -8), headPitch: -2 }), true));   // both arms under a load (add "walk" first: this one keeps the legs)

// ---- flying (the monk, 2026-12-22): face down, arms spread. Use with actor "wings" and "rise" (height) + "path" (ground track). The body lies along its heading
const spread = (roll: number, pitch = 0) => ({ ...pair("shoulderRoll", roll), ...pair("shoulderPitch", pitch) });
clips.add("wingsOut", bake(40, (f) => ({ ...spread(84 + 5 * Math.sin((f / 40) * Math.PI * 2)), torsoPitch: -3, headPitch: -6 }), true));   // standing proud, wings spread
clips.add("glide", bake(40, (f) => {
  const a = (f / 40) * Math.PI * 2;
  return { torsoPitch: 80 + 3 * Math.sin(a), bank: 5 * Math.sin(a * 1), ...spread(88 + 7 * Math.sin(a * 2)), ...pair("hipPitch", -7 + 5 * Math.sin(a), -7 - 5 * Math.sin(a)), headPitch: -52, headRoll: 3 * Math.sin(a), rootY: 0.25 * Math.sin(a * 2) };
}, true));
clips.add("flapPanic", bake(24, (f) => {
  const a = (f / 24) * Math.PI * 2;
  return { torsoPitch: 66 + 16 * Math.sin(a), bank: 38 * Math.sin(a + 0.6), "L.shoulderRoll": 92 + 38 * Math.sin(a * 3), "R.shoulderRoll": 92 + 38 * Math.sin(a * 3 + 1.2), ...pair("shoulderPitch", 16 * Math.sin(a * 2), -16 * Math.sin(a * 2)),
    ...pair("hipPitch", 34 * Math.sin(a * 3), -34 * Math.sin(a * 3)), headPitch: -40, headRoll: 14 * Math.sin(a * 2), rootY: 0.5 * Math.sin(a * 2) };
}, true));
// off a ledge: crouch (0-7), spring (7-12), tip over into the glide by 22
clips.add("leapOff", bake(40, (f) => {
  const c = ramp(0, 6, f) * (1 - ramp(7, 11, f)), t = ramp(9, 22, f);
  return { torsoPitch: 24 * c + 80 * t, ...spread(84 + 34 * c - 6 * Math.sin(t * Math.PI) + (f > 22 ? 6 * Math.sin((f - 22) * 0.35) : 0)), ...pair("hipPitch", 38 * c - 7 * t, 38 * c - 12 * t), headPitch: -8 - 44 * t, rootY: 0.3 * c, rootZ: 0 };
}));
// comes down feet first from a glide and folds up on the ground: hits at frame 8
clips.add("crashLegs", bake(40, (f) => {
  const t = ramp(0, 8, f), hit = ramp(8, 13, f), k = f > 8 ? Math.exp(-(f - 8) / 5) : 0;
  return { torsoPitch: mixp(mixp(70, -14, t), 62, hit), ...spread(mixp(100, 116, t) - 30 * hit + 14 * k * Math.sin(f * 2)), ...pair("hipPitch", mixp(-7, 46, t) + 34 * hit, mixp(-7, 28, t) + 40 * hit), headPitch: mixp(-46, 10, t) + 12 * k, headRoll: 16 * k * Math.sin(f * 1.6), rootY: -1.35 * hit + 0.5 * k * Math.abs(Math.sin((f - 8) * 0.6)), rootZ: 0 };
}));
clips.add("sitHurt", bake(30, (f) => ({ torsoPitch: -9 + 1.5 * Math.sin((f / 15) * Math.PI * 2), rootY: -1.5, ...pair("hipPitch", 84, 88), ...pair("shoulderPitch", -26), ...pair("shoulderRoll", 20), headPitch: 6 + 3 * Math.sin((f / 15) * Math.PI * 2), headRoll: 5 * Math.sin((f / 30) * Math.PI * 2) }), true));   // on the ground, legs straight out, propped on the hands
// on crutches (prop "crutches"): both sticks forward, then the body swings after them. Steps follow the path
clips.add("hobble", bake(24, (f) => {
  const a = Math.sin((f / 24) * Math.PI * 2);
  return { torsoPitch: 12 + 5 * a, ...pair("shoulderPitch", 14 + 13 * a), ...pair("shoulderRoll", 13), ...pair("hipPitch", 14 * a - 6, 5 * a), headPitch: -4 - 4 * a, headRoll: 3 * a, rootY: 0.12 * Math.max(0, -a) };
}, true));

// sneaking on tiptoe: high knees, soft long steps, a hunched back, hands up like paws. Steps follow the path (2.6 studs a loop)
clips.add("tiptoe", bake(30, (f) => {
  const a = (f / 30) * Math.PI * 2, s = Math.sin(a), up = (v: number) => Math.max(0, v);
  return { torsoPitch: 13 + 3 * Math.sin(a * 2), "L.hipPitch": 58 * up(s) - 12 * up(-s), "R.hipPitch": 58 * up(-s) - 12 * up(s), "L.shoulderPitch": 62 - 16 * s, "R.shoulderPitch": 62 + 16 * s, ...pair("shoulderRoll", 14), headPitch: -9, headRoll: 5 * s, rootY: 0.32 * Math.abs(s) };
}, true));
clips.add("tiptoeCarry", bake(30, (f) => ({ torsoPitch: 4 + 2 * Math.sin((f / 15) * Math.PI * 2), ...pair("shoulderPitch", 60 + 2 * Math.sin((f / 15) * Math.PI * 2)), ...pair("shoulderRoll", -12) }), true));   // add after tiptoe: both hands on a pan
clips.add("hush", { tracks: { "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 5, v: 110, ease: "backOut" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: -30, ease: "backOut" }], torsoPitch: [{ f: 0, v: 0 }, { f: 6, v: 11, ease: "sine" }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: 6, ease: "sine" }] } });   // a finger on the lips

// ---- no gravity (2026-12-22). One slow breath of 60 frames, 0.35 studs up and down: give ropes and chairs on the same body bob [0.35, 60, 0]
const drift = (f: number) => 0.35 * Math.sin((f / 60) * Math.PI * 2);
clips.add("floatTied", bake(60, (f) => {   // upright on the end of a rope, limbs drifting
  const a = (f / 60) * Math.PI * 2;
  return { rootY: drift(f), ...pair("shoulderRoll", 52 + 12 * Math.sin(a), 58 - 12 * Math.sin(a + 0.8)), ...pair("shoulderPitch", 22 * Math.sin(a + 1), -18 * Math.sin(a)), ...pair("hipPitch", 16 + 14 * Math.sin(a), -8 - 14 * Math.sin(a + 0.5)), ...pair("hipRoll", 7), headPitch: 4 * Math.sin(a), headRoll: 5 * Math.sin(a + 1) };
}, true));
clips.add("sitFloat", bake(60, (f) => { const a = (f / 60) * Math.PI * 2; return { rootY: drift(f) - 0.2, ...pair("hipPitch", 86, 88), ...pair("shoulderPitch", 52 + 7 * Math.sin(a * 6), 52 - 7 * Math.sin(a * 6)), ...pair("shoulderRoll", -13), headPitch: 13 + 2 * Math.sin(a * 2) }; }, true));   // in a chair, knitting
clips.add("floatPanic", bake(40, (f) => {  // swimming in the air: arms windmill, legs run, the body rocks round its middle
  const a = (f / 40) * Math.PI * 2, th = 16 * Math.sin(a);
  return { ...about(th, C + 0.3 * Math.sin(a), 0), bank: 12 * Math.sin(a + 0.9), ...pair("shoulderPitch", 100 + 70 * Math.sin(a * 2), 100 - 70 * Math.sin(a * 2)), ...pair("shoulderRoll", 38 + 14 * Math.cos(a * 2), 38 - 14 * Math.cos(a * 2)), ...pair("hipPitch", 48 * Math.sin(a * 2), -48 * Math.sin(a * 2)), headPitch: -8, headRoll: 9 * Math.sin(a * 2) };
}, true));
clips.add("hugTight", bake(24, (f) => { const a = (f / 24) * Math.PI * 2; return { ...pair("shoulderPitch", 84), ...pair("shoulderRoll", 6), torsoPitch: 8, headPitch: -6, headRoll: 8, ...pair("hipPitch", 20 + 26 * Math.sin(a * 2), 20 - 26 * Math.sin(a * 2)), ...pair("hipRoll", 10) }; }, true));   // arms round something big in front
// ---- round the campfire (2026-12-23): sitting on a log (seat about 1.15 high), knees bent toward the fire. Layer arm clips on top
// sitting at a table with the hands in the lap: clear of a table edge 1.4 in front
clips.add("sitTable", bake(60, (f) => { const a = (f / 60) * Math.PI * 2; return { rootY: -0.45, torsoPitch: 5 + 1.2 * Math.sin(a), ...pair("hipPitch", 62, 64), "R.shoulderPitch": 18 + 1.5 * Math.sin(a), "R.shoulderRoll": -4, "L.shoulderPitch": 14 - 1.5 * Math.sin(a), "L.shoulderRoll": -4, headPitch: 2 + 1.5 * Math.sin(a) }; }, true));
clips.add("sitLog", bake(60, (f) => { const a = (f / 60) * Math.PI * 2; return { rootY: -0.45, torsoPitch: 5 + 1.2 * Math.sin(a), ...pair("hipPitch", 62, 64), "R.shoulderPitch": 52 + 1.5 * Math.sin(a), "R.shoulderRoll": -4, "L.shoulderPitch": 40, "L.shoulderRoll": -8, headPitch: 2 + 1.5 * Math.sin(a) }; }, true));   // right hand holds the marshmallow stick
clips.add("holdPhone", { tracks: { "R.shoulderPitch": [{ f: 0, v: 40 }, { f: 5, v: 104, ease: "backOut" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: 30, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 5, v: -14, ease: "smooth" }] } });   // a selfie from above: right arm up and out to the lens, face lifted
clips.add("headTip", { tracks: { headRoll: [{ f: 0, v: 0 }, { f: 10, v: 24, ease: "sine" }] } });   // all heads tip the same way at once
clips.add("headTipBack", { tracks: { headRoll: [{ f: 0, v: 24 }, { f: 12, v: -24, ease: "sine" }] } });   // and over to the other side, still together
clips.add("shush", { tracks: { "R.shoulderPitch": [{ f: 0, v: 40 }, { f: 6, v: 85, ease: "backOut" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 6, v: 54, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 0 }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: -4, ease: "sine" }] } });   // a closed hand in front of the lips (never one raised finger: on a block hand it reads as a rude sign)
clips.add("shushUp", { tracks: { "R.shoulderPitch": [{ f: 0, v: 40 }, { f: 6, v: 95, ease: "backOut" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 6, v: 52, ease: "smooth" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 0 }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: -4, ease: "sine" }] } });   // the same for a camera above eye height
clips.add("unshush", { tracks: { "R.shoulderPitch": [{ f: 0, v: 85 }, { f: 9, v: 50, ease: "smooth" }], "R.shoulderSwing": [{ f: 0, v: 54 }, { f: 9, v: 8, ease: "smooth" }] } });   // the hand comes down again before he talks
clips.add("torchUp", { loop: true, period: 20, tracks: { "R.shoulderPitch": [{ f: 0, v: 82 }, { f: 10, v: 88, ease: "sine" }, { f: 20, v: 82, ease: "sine" }], "R.shoulderRoll": [{ f: 0, v: 14 }] } });   // over a walk: the torch is held up in front, it only bobs
clips.add("torchDip", { tracks: { "R.shoulderPitch": [{ f: 0, v: 84 }, { f: 2, v: 84 }, { f: 9, v: 14, ease: "easeInOutQuad" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 9, v: 20, ease: "smooth" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 9, v: -16, ease: "smooth" }], torsoPitch: [{ f: 0, v: 0 }, { f: 2, v: 0 }, { f: 9, v: 10, ease: "easeInOutQuad" }], headPitch: [{ f: 0, v: 0 }, { f: 9, v: 4, ease: "smooth" }] } });   // the raised torch goes down into the wood
clips.add("torchLeave", { tracks: { "L.shoulderPitch": [{ f: 0, v: -16 }, { f: 9, v: 0, ease: "smooth" }], "R.shoulderPitch": [{ f: 0, v: 14 }, { f: 9, v: 0, ease: "smooth" }], "R.shoulderSwing": [{ f: 0, v: 20 }, { f: 9, v: 0, ease: "smooth" }], torsoPitch: [{ f: 0, v: 10 }, { f: 9, v: 0, ease: "easeInOutQuad" }], headPitch: [{ f: 0, v: 4 }, { f: 9, v: 0, ease: "smooth" }] } });   // lets go of it and stands up again
clips.add("wonder", { tracks: { "R.shoulderPitch": [{ f: 0, v: 52 }, { f: 7, v: 72, ease: "smooth" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 7, v: 44, ease: "smooth" }], headRoll: [{ f: 0, v: 0 }, { f: 9, v: 9, ease: "sine" }], headPitch: [{ f: 0, v: 0 }, { f: 9, v: -8, ease: "sine" }] } });   // hand under the chin, face free
clips.add("countOff", { tracks: { "R.shoulderPitch": [{ f: 0, v: 62 }, { f: 4, v: 98, ease: "backOut" }, { f: 9, v: 98 }, { f: 13, v: 62, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 4, v: 7, ease: "smooth" }, { f: 10, v: 0, ease: "smooth" }] } });   // one stab of the finger per head counted
clips.add("pointSelf", { tracks: { "R.shoulderPitch": [{ f: 0, v: 52 }, { f: 5, v: 66, ease: "backOut" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 5, v: 52, ease: "backOut" }], headPitch: [{ f: 0, v: 0 }, { f: 5, v: 8, ease: "smooth" }] } });   // hand on the own chest: "five... is me?"
clips.add("leanAside", { tracks: { torsoRoll: [{ f: 0, v: 0 }, { f: 10, v: 13, ease: "easeInOutQuad" }], headYaw: [{ f: 0, v: 0 }, { f: 10, v: -30, ease: "smooth" }], "L.shoulderPitch": [{ f: 0, v: 40 }, { f: 12, v: 88, ease: "smooth" }], "L.shoulderSwing": [{ f: 0, v: 0 }, { f: 12, v: 24, ease: "smooth" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 8, v: 38, ease: "smooth" }], "R.shoulderPitch": [{ f: 0, v: 52 }, { f: 8, v: 44, ease: "smooth" }] } });   // leans over to the neighbour on the right, hand up beside the mouth
clips.add("chew", bake(12, (f) => ({ headPitch: 3 + 5 * Math.sin((f / 12) * Math.PI * 2), "R.shoulderPitch": 88, "R.shoulderSwing": 18, "L.shoulderPitch": 40, "L.shoulderRoll": -8 }), true));
clips.add("chewStop", { tracks: { headPitch: [{ f: 0, v: 4 }, { f: 3, v: 0, ease: "snap" }], headYaw: [{ f: 0, v: 0 }, { f: 9, v: 0 }, { f: 20, v: 24, ease: "easeInOutQuad" }], "R.shoulderPitch": [{ f: 0, v: 88 }, { f: 1, v: 88 }] } });   // stops dead; only the head turns
clips.add("readPhone", { tracks: { "R.shoulderPitch": [{ f: 0, v: 70 }], "R.shoulderRoll": [{ f: 0, v: 0 }], "L.shoulderPitch": [{ f: 0, v: 70 }], "L.shoulderRoll": [{ f: 0, v: 0 }], headPitch: [{ f: 0, v: 4 }, { f: 9, v: 20, ease: "smooth" }], "R.shoulderSwing": [{ f: 0, v: 26 }], "L.shoulderSwing": [{ f: 0, v: 26 }], torsoPitch: [{ f: 0, v: 4 }] } });   // both hands on a phone in front of the chest
clips.add("lookDown", { tracks: { headPitch: [{ f: 0, v: 0 }, { f: 8, v: 26, ease: "smooth" }] } });
clips.add("bobAlong", bake(60, (f) => ({ rootY: drift(f) }), true));
clips.add("lookUp", { tracks: { headPitch: [{ f: 0, v: 0 }, { f: 7, v: -34, ease: "smooth" }] } });
clips.add("hugOver", bake(24, (f) => { const a = (f / 24) * Math.PI * 2; return { ...pair("shoulderPitch", 80), ...pair("shoulderRoll", 4), torsoPitch: 6, headPitch: -8, headRoll: 6 * Math.sin(a), ...pair("hipPitch", -14 + 16 * Math.sin(a * 2), -14 - 16 * Math.sin(a * 2)) }; }, true));   // arms over the back of an animal, legs kicking behind it

// ---- holding your breath (2026-12-24)
clips.add("breatheIn", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 0 }, { f: 6, v: 16, ease: "smooth" }]), ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 6, v: 16, ease: "backOut" }]), torsoPitch: [{ f: 0, v: 0 }, { f: 6, v: -9, ease: "backOut" }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: -5, ease: "smooth" }], rootY: [{ f: 0, v: 0 }, { f: 6, v: 0.1, ease: "smooth" }] } });   // chest out, up on the toes, and stays
clips.add("breatheOut", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 16 }, { f: 8, v: 30, ease: "easeOutQuad" }]), ...both("shoulderRoll", [{ f: 0, v: 16 }, { f: 8, v: 2, ease: "easeOutQuad" }]), torsoPitch: [{ f: 0, v: -9 }, { f: 8, v: 24, ease: "easeOutQuad" }, { f: 26, v: 15, ease: "smooth" }], headPitch: [{ f: 0, v: -5 }, { f: 8, v: 14, ease: "easeOutQuad" }] } });
clips.add("hic", { tracks: { rootY: [{ f: 0, v: 0 }, { f: 2, v: 0.75, ease: "easeOutQuad" }, { f: 6, v: 0, ease: "easeInQuad" }, { f: 8, v: -0.12, ease: "easeOutQuad" }, { f: 11, v: 0, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 2, v: -22, ease: "snap" }, { f: 9, v: 0, ease: "smooth" }], ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 2, v: 38, ease: "snap" }, { f: 9, v: 4, ease: "smooth" }]), ...both("shoulderPitch", [{ f: 0, v: 10 }, { f: 2, v: 30, ease: "snap" }, { f: 9, v: 10, ease: "smooth" }]), ...both("hipPitch", [{ f: 0, v: 0 }, { f: 2, v: 14, ease: "snap" }, { f: 6, v: 0, ease: "smooth" }]) } });
// the same hiccup out of handsOnMouth: the arms fly off the face instead of being gone in one frame
clips.add("hicOff", { tracks: { rootY: [{ f: 0, v: 0 }, { f: 2, v: 0.75, ease: "easeOutQuad" }, { f: 6, v: 0, ease: "easeInQuad" }, { f: 8, v: -0.12, ease: "easeOutQuad" }, { f: 11, v: 0, ease: "smooth" }], headPitch: [{ f: 0, v: 6 }, { f: 3, v: -22, ease: "easeOutQuad" }, { f: 10, v: 0, ease: "smooth" }], ...both("shoulderRoll", [{ f: 0, v: 0 }, { f: 5, v: 40, ease: "easeOutQuad" }, { f: 15, v: 10, ease: "smooth" }]), ...both("shoulderPitch", [{ f: 0, v: 80 }, { f: 5, v: 46, ease: "easeOutQuad" }, { f: 15, v: 12, ease: "smooth" }]), ...both("shoulderSwing", [{ f: 0, v: 47 }, { f: 4, v: -8, ease: "easeOutQuad" }, { f: 15, v: 0, ease: "smooth" }]), ...both("hipPitch", [{ f: 0, v: 0 }, { f: 2, v: 14, ease: "snap" }, { f: 6, v: 0, ease: "smooth" }]) } });
// the ground kicks once under the feet (a giant step close by)
clips.add("jolt", { tracks: { rootY: [{ f: 0, v: 0 }, { f: 2, v: 0.34, ease: "easeOutQuad" }, { f: 5, v: 0, ease: "easeInQuad" }, { f: 7, v: -0.08, ease: "easeOutQuad" }, { f: 10, v: 0, ease: "smooth" }], ...both("shoulderRoll", [{ f: 0, v: 14 }, { f: 3, v: 30, ease: "easeOutQuad" }, { f: 10, v: 14, ease: "smooth" }]), ...both("hipPitch", [{ f: 4, v: 0 }, { f: 7, v: 6, ease: "easeOutQuad" }, { f: 11, v: 0, ease: "smooth" }]) } });
// a sneeze: head goes back and back (0-14), then the whole body whips forward (15), and slowly up again
clips.add("sneeze", { tracks: { headPitch: [{ f: 0, v: 0 }, { f: 7, v: -14, ease: "smooth" }, { f: 9, v: -11, ease: "smooth" }, { f: 14, v: -26, ease: "smooth" }, { f: 17, v: 30, ease: "easeOutQuad" }, { f: 30, v: 8, ease: "smooth" }], torsoPitch: [{ f: 0, v: 0 }, { f: 14, v: -10, ease: "smooth" }, { f: 17, v: 34, ease: "easeOutQuad" }, { f: 30, v: 10, ease: "smooth" }], ...both("shoulderRoll", [{ f: 0, v: 4 }, { f: 14, v: 26, ease: "smooth" }, { f: 17, v: 44, ease: "easeOutQuad" }, { f: 30, v: 10, ease: "smooth" }]), ...both("shoulderPitch", [{ f: 0, v: 10 }, { f: 14, v: 22, ease: "smooth" }, { f: 17, v: -30, ease: "easeOutQuad" }, { f: 30, v: 6, ease: "smooth" }]), rootY: [{ f: 0, v: 0 }, { f: 14, v: 0.05 }, { f: 16, v: 0.35, ease: "easeOutQuad" }, { f: 20, v: 0, ease: "easeInQuad" }] } });
// one closed hand over the nose, under the eyes; the other arm pressed to the side
clips.add("pinchNose", { tracks: { "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 4, v: 92, ease: "backOut" }], "R.shoulderSwing": [{ f: 0, v: 0 }, { f: 4, v: 52, ease: "backOut" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 4, v: 12, ease: "smooth" }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 4, v: 14, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 4, v: 4, ease: "smooth" }] } });
// both arms straight ahead at mouth height, shoving something in with four short pushes
clips.add("stuff", bake(9, (f) => { const k = Math.max(0, Math.sin((f / 9) * Math.PI * 2)); return { ...pair("shoulderPitch", 82 + 5 * k), ...pair("shoulderSwing", 24), torsoPitch: 3 + 8 * k, headPitch: -2 }; }, true));
// arms out stiff, too shocked to use them (a loaf in the mouth)
clips.add("armsOff", bake(6, (f) => ({ ...pair("shoulderPitch", 14), ...pair("shoulderRoll", 40 + (f % 3) * 2), headPitch: -6 + (f % 2) }), true));
clips.add("handsOnMouth", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 20 }, { f: 3, v: 80, ease: "backOut" }]), ...both("shoulderSwing", [{ f: 0, v: 0 }, { f: 3, v: 47, ease: "backOut" }]), headPitch: [{ f: 0, v: 0 }, { f: 3, v: 6, ease: "smooth" }] } });   // both hands clapped over the mouth
clips.add("headstand", bake(24, (f) => { const a = (f / 24) * Math.PI * 2; return { ...about(180 + 2.5 * Math.sin(a), 3.05, 0), ...pair("shoulderPitch", 176), ...pair("shoulderRoll", 34), ...pair("hipPitch", 34 * Math.sin(a * 2), -34 * Math.sin(a * 2)), torsoRoll: 3 * Math.sin(a) }; }, true));   // on his head, hands on the floor, legs kicking (face looks the other way: turn him 180)
clips.add("pourOver", bake(20, (f) => { const a = (f / 20) * Math.PI * 2; return { ...pair("shoulderPitch", 156 + 3 * Math.sin(a), 156 - 3 * Math.sin(a)), ...pair("shoulderRoll", -4), torsoPitch: -8, headPitch: -44 + 2 * Math.sin(a * 2) }; }, true));   // holding something over his own open mouth
clips.add("throwFar", { tracks: { "R.shoulderPitch": [{ f: 0, v: 20 }, { f: 9, v: 205, ease: "smooth" }, { f: 12, v: 70, ease: "linear" }, { f: 16, v: 34, ease: "easeOutQuad" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 9, v: 80, ease: "smooth" }, { f: 13, v: -30, ease: "easeOutQuad" }], torsoPitch: [{ f: 0, v: 0 }, { f: 9, v: -20, ease: "smooth" }, { f: 12, v: 30, ease: "linear" }, { f: 22, v: 16, ease: "smooth" }], headPitch: [{ f: 0, v: 0 }, { f: 9, v: 8, ease: "smooth" }, { f: 12, v: -16, ease: "linear" }], "R.hipPitch": [{ f: 0, v: 0 }, { f: 9, v: 18, ease: "smooth" }, { f: 12, v: -26, ease: "linear" }], "L.hipPitch": [{ f: 0, v: 0 }, { f: 9, v: -10, ease: "smooth" }, { f: 12, v: 28, ease: "linear" }] } });

// ---- hit by a truck and not moved (2026-12-25, "strong"): contact on frame 12. Hands up, eyes shut; nothing. A look back over the shoulder, then a small guilty shrug
clips.add("unmoved", { tracks: {
  ...both("shoulderPitch", [{ f: 0, v: 118 }, { f: 4, v: 126, ease: "sine" }, { f: 8, v: 116, ease: "sine" }, { f: 11, v: 104, ease: "smooth" }, { f: 14, v: 122, ease: "easeOutQuad" }, { f: 20, v: 112, ease: "smooth" }, { f: 27, v: 110 }, { f: 35, v: 12, ease: "smooth" }, { f: 54, v: 8 }, { f: 59, v: 44, ease: "backOut" }]),
  ...both("shoulderRoll", [{ f: 0, v: 34 }, { f: 11, v: 40, ease: "smooth" }, { f: 27, v: 40 }, { f: 35, v: 5, ease: "smooth" }, { f: 54, v: 5 }, { f: 59, v: 34, ease: "backOut" }]),
  torsoPitch: [{ f: 0, v: -5 }, { f: 11, v: 5, ease: "smooth" }, { f: 13, v: 11, ease: "easeOutQuad" }, { f: 21, v: 5, ease: "smooth" }, { f: 27, v: 5 }, { f: 35, v: 0, ease: "smooth" }, { f: 54, v: 0 }, { f: 59, v: -4, ease: "backOut" }],
  headPitch: [{ f: 0, v: -6 }, { f: 11, v: 12, ease: "smooth" }, { f: 13, v: 20, ease: "easeOutQuad" }, { f: 21, v: 12, ease: "smooth" }, { f: 27, v: 10 }, { f: 33, v: -2, ease: "smooth" }, { f: 54, v: 0 }, { f: 59, v: 5, ease: "smooth" }],
  headYaw: [{ f: 0, v: 0 }, { f: 35, v: 0 }, { f: 40, v: 74, ease: "backOut" }, { f: 50, v: 78, ease: "sine" }, { f: 55, v: 0, ease: "smooth" }],
  headRoll: [{ f: 0, v: 0 }, { f: 55, v: 0 }, { f: 60, v: 8, ease: "backOut" }],
} });
// the driver of that truck: both hands on the wheel, leaning back on the brake; thrown at the wheel (12), up off the seat, down again (32)
clips.add("crashDrive", { tracks: {
  ...both("shoulderPitch", [{ f: 0, v: 78 }, { f: 12, v: 84 }, { f: 16, v: 122, ease: "easeOutQuad" }, { f: 26, v: 150, ease: "smooth" }, { f: 34, v: 96, ease: "easeInQuad" }, { f: 42, v: 82, ease: "smooth" }]),
  ...both("shoulderRoll", [{ f: 0, v: -8 }, { f: 12, v: -8 }, { f: 18, v: 22, ease: "smooth" }, { f: 34, v: 4, ease: "smooth" }]),
  torsoPitch: [{ f: 0, v: -9 }, { f: 12, v: -11 }, { f: 16, v: 25, ease: "easeOutQuad" }, { f: 25, v: 9, ease: "smooth" }, { f: 32, v: 14, ease: "smooth" }, { f: 40, v: 4, ease: "smooth" }],
  headPitch: [{ f: 0, v: 4 }, { f: 12, v: 6 }, { f: 17, v: -12, ease: "easeOutQuad" }, { f: 32, v: 14, ease: "smooth" }, { f: 38, v: 0, ease: "smooth" }],
  rootY: [{ f: 0, v: 0 }, { f: 13, v: 0 }, { f: 22, v: 0.5, ease: "easeOutQuad" }, { f: 32, v: -0.1, ease: "easeInQuad" }, { f: 38, v: 0, ease: "smooth" }],
} });
clips.add("drive", { tracks: { ...both("shoulderPitch", [{ f: 0, v: 78 }]), ...both("shoulderRoll", [{ f: 0, v: -8 }]), torsoPitch: [{ f: 0, v: -9 }], headPitch: [{ f: 0, v: 4 }] } });   // sitting at the wheel
// rooted to the spot, screaming: both hands shake beside the head, the whole body trembles, he shrinks back
clips.add("panicStand", bake(12, (f) => { const a = (f / 12) * Math.PI * 2; return { ...pair("shoulderPitch", 128 + 13 * Math.sin(a * 2), 128 - 13 * Math.sin(a * 2)), ...pair("shoulderRoll", 40 + 7 * Math.sin(a * 2 + 1)), torsoPitch: -8 + 2.2 * Math.sin(a * 3), torsoRoll: 2.4 * Math.sin(a), headPitch: -9 + 2 * Math.sin(a * 3), headYaw: 5 * Math.sin(a * 3), rootY: -0.05 + 0.05 * Math.sin(a * 2) }; }, true));
// ---- the town on one rope (2026-12-25)
clips.add("edgeHang", bake(36, (f) => { const a = (f / 36) * Math.PI * 2; return { ...pair("shoulderPitch", 176), ...pair("shoulderRoll", 13), headPitch: -7 + 2 * Math.sin(a * 2), headRoll: 3 * Math.sin(a), ...pair("hipPitch", 18 * Math.sin(a * 2), -18 * Math.sin(a * 2)), torsoRoll: 2.5 * Math.sin(a) }; }, true));   // by both hands from an edge, legs kicking
clips.add("ropeCling", bake(30, (f) => { const a = (f / 30) * Math.PI * 2; return { ...pair("shoulderPitch", 188), ...pair("shoulderRoll", -13), headPitch: -34 + 1.5 * Math.sin(a * 2), headRoll: 4, ...pair("hipPitch", 26 + 3 * Math.sin(a), -12 - 3 * Math.sin(a)), torsoRoll: 1.5 * Math.sin(a) }; }, true));   // both hands round a rope above his head, back against it, looking up
clips.add("touchRope", bake(20, (f) => { const a = (f / 20) * Math.PI * 2; return { "L.shoulderPitch": 97 + 1.2 * Math.sin(a), "L.shoulderRoll": -8, "R.shoulderPitch": -14, "R.shoulderRoll": 16, headYaw: -42, headPitch: 2, torsoPitch: 6 }; }, true));   // one careful hand on it, the face to the viewer
// hanging from an edge behind him, face out: both hands clamp the edge, the body swings, the legs kick out of step
clips.add("edgeGrip", bake(40, (f) => { const a = (f / 40) * Math.PI * 2, s = Math.sin(a); return { ...pair("shoulderPitch", 199 + 2 * s, 199 - 2 * s), ...pair("shoulderRoll", 5 + 3 * s, 5 - 3 * s), headPitch: -30 + 5 * Math.sin(a * 2 + 0.6), headYaw: 8 * Math.sin(a + 1.2), ...pair("hipPitch", 6 + 26 * Math.sin(a * 3), 6 - 26 * Math.sin(a * 3 + 0.5)), ...pair("hipRoll", 6), torsoRoll: 3.5 * s }; }, true));
// a long telescope at the right eye: both hands on the tube, a slow sweep
clips.add("scopeHold", bake(60, (f) => { const a = (f / 60) * Math.PI * 2; return { "R.shoulderPitch": 113 + Math.sin(a), "R.shoulderRoll": -14, "L.shoulderPitch": 108 + Math.sin(a), "L.shoulderRoll": -30, headPitch: -4 + Math.sin(a), torsoPitch: 3 }; }, true));
// a friendly wave that goes on and on (a kid on a beach)
clips.add("waveOn", bake(24, (f) => { const a = (f / 24) * Math.PI * 2; return { "R.shoulderPitch": 168, "R.shoulderRoll": 34 + 20 * Math.sin(a), torsoRoll: 2 * Math.sin(a), rootY: 0.05 * Math.abs(Math.sin(a)) }; }, true));
// lying on the front over an edge, both arms straight down, holding on to somebody
clips.add("reachDown", bake(30, (f) => { const a = (f / 30) * Math.PI * 2; return { ...pair("shoulderPitch", 92 + 2 * Math.sin(a), 92 + 2 * Math.sin(a)), ...pair("shoulderRoll", -14), headPitch: -52 + 2 * Math.sin(a * 2), ...pair("hipPitch", -6 + 5 * Math.sin(a), -6 - 5 * Math.sin(a)) }; }, true));
// pushing with everything against something that will not move: braced, trembling, one foot slips and steps back in
clips.add("pushHard", bake(40, (f) => { const a = (f / 40) * Math.PI * 2, t = 0.8 * Math.sin(a * 10); return { torsoPitch: 17 + 2 * Math.sin(a) + t, ...pair("shoulderPitch", 76 - 3 * Math.sin(a) + t, 76 - 3 * Math.sin(a) - t), ...pair("shoulderRoll", 4), headPitch: -14 + 3 * Math.sin(a), ...pair("hipPitch", 24 + 12 * Math.max(0, Math.sin(a)), -24 + 14 * Math.max(0, Math.sin(a + Math.PI))) }; }, true));
// ---- the flying city (2026-12-26): pedaling on a stand, hands on the bar, the whole body works
clips.add("pedal", bake(16, (f) => { const a = (f / 16) * Math.PI * 2, s = Math.sin(a); return { ...pair("shoulderPitch", 68 + 3 * s, 68 - 3 * s), ...pair("shoulderRoll", -4), torsoPitch: 13 + 1.5 * Math.sin(a * 2), torsoRoll: 3.5 * s, headPitch: -9 + 2 * Math.sin(a * 2), headRoll: -3 * s, ...pair("hipPitch", 48 + 27 * s, 48 - 27 * s), rootY: 0.05 * Math.sin(a * 2) }; }, true));
// lumi: one palm flat on a window pane (the arm straight ahead, a little up), the other arm held back; and both palms
clips.add("handOnGlass", { tracks: { "R.shoulderPitch": [{ f: 0, v: 0 }, { f: 5, v: 104, ease: "settle" }], "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: -4 }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 6, v: -14 }], torsoPitch: [{ f: 0, v: 0 }, { f: 5, v: -3 }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: -8 }] } });
clips.add("handOnGlassL", { tracks: Object.fromEntries(Object.entries(clips.get("handOnGlass").tracks).map(([k, v]) => [k.replace(/^([LR])\./, (_, a) => (a === "L" ? "R." : "L.")), v])) });
// he stands along the window: the right arm straight out to the side, palm on the pane, leaning away from it, the face turned to us
clips.add("handOnGlassSide", { tracks: { "R.shoulderRoll": [{ f: 0, v: 0 }, { f: 5, v: 94, ease: "settle" }], "L.shoulderPitch": [{ f: 0, v: 0 }, { f: 6, v: -10 }], "L.shoulderRoll": [{ f: 0, v: 0 }, { f: 6, v: 20 }], headYaw: [{ f: 0, v: 0 }, { f: 6, v: 24 }], headPitch: [{ f: 0, v: 0 }, { f: 6, v: -5 }], torsoPitch: [{ f: 0, v: 0 }, { f: 5, v: -5 }] } });
// ---- true steps (lumi, 2026-12-27): a foot is planted, stays exactly where it stands while the body rolls over it from heel to toe, then swings forward clear of the ground.
// The body rides on the planted foot, so nothing slides or sinks. GAIT_STRIDE = ground covered by one loop; reel.ts ties the clip to the distance walked.
export const GAIT_STRIDE: Record<string, number> = {};
const HEEL = -0.59, TOE = 0.79, LEG_ = 2, rad = Math.PI / 180;
const gait = (name: string, period: number, reach: number, stance: number, o: { lean: number; arm: number; armBase?: number; lift: number; hop?: number; roll?: number; head?: number; open?: number }) => {
  const at = (th: number) => { const c = th > 0 ? HEEL : TOE; return c * Math.cos(th) + LEG_ * Math.sin(th) - c; };   // how far ahead of the hip the resting corner is, joined over heel and toe
  const m = reach * rad, D = at(m) - at(-m), ST = period * stance, v = D / ST, theta = (x: number) => { let a = -m, b = m; for (let i = 0; i < 50; i++) { const c = (a + b) / 2; if (at(c) < x) a = c; else b = c; } return (a + b) / 2; };
  GAIT_STRIDE[name] = v * period;
  const leg = (f: number) => { const q = ((f % period) + period) % period; if (q < ST) return { th: theta(at(m) - v * q), up: 0, down: true }; const u = (q - ST) / (period - ST); return { th: -m + 2 * m * (u * u * (3 - 2 * u)), up: o.lift * Math.sin(Math.PI * u) ** 1.2, down: false }; };
  const low = (l: { th: number; up: number }) => { const t = o.lean * rad; return (LEG_ + l.up) * Math.cos(t) + Math.min(...[HEEL, TOE].map((c) => -LEG_ * Math.cos(l.th) + c * Math.sin(l.th))); };   // height of the lowest corner when the root is at 0
  const n = period, ride = (f: number) => { const a = leg(f), b = leg(f + period / 2); if (a.down || b.down) return Math.max(...[a, b].filter((x) => x.down).map((x) => -low(x)));
    const h = period / 2, e = ((f % h) + h) % h, s0 = ST % h, u = (e - s0) / (h - s0); return -low({ th: m, up: 0 }) + (o.hop ?? 0) * 4 * u * (1 - u); };       // both feet in the air: a small flight
  clips.add(name, bake(n, (f) => { const a = leg(f), b = leg(f + period / 2), w = (f / period) * Math.PI * 2, sw = Math.cos(w - ST / period * Math.PI * 0.5);
    return { "L.hipPitch": a.th / rad + o.lean, "R.hipPitch": b.th / rad + o.lean, "L.hipLift": a.up, "R.hipLift": b.up, rootY: ride(f), torsoPitch: o.lean, torsoRoll: (o.roll ?? 0) * Math.sin(w), headRoll: -(o.roll ?? 0) * 0.7 * Math.sin(w), headPitch: (o.head ?? 0) + 1.2 * Math.cos(w * 2),
      "L.shoulderPitch": (o.armBase ?? 0) - o.arm * sw, "R.shoulderPitch": (o.armBase ?? 0) + o.arm * sw, ...pair("shoulderRoll", o.open ?? 3) }; }, true));
};
gait("walkTrue", 24, 25, 0.5, { lean: 2, arm: 24, lift: 0.26, roll: 1.6 });
gait("runTrue", 16, 40, 0.38, { lean: 13, arm: 58, armBase: 8, lift: 0.62, hop: 0.34, roll: 2.4, head: -8, open: 9 });
gait("runScared", 14, 40, 0.38, { lean: 17, arm: 16, armBase: 152, lift: 0.62, hop: 0.36, roll: 3, head: -12, open: 16 });   // arms up, screaming
