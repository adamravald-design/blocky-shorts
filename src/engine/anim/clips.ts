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
// SKYDIVE (owner, 2026-12-20, v3): a 2 s hook. Falls 480 studs at terminal speed (~8.3 studs/frame) FACE DOWN, the camera above filming his back,
// flailing like a real falling person (arms spread and flapping out of phase, legs kicking up and down, head wobble, body rocking),
// flips upright f46-55 and slams down at f58 (crouch + spring), settled by f72.
{
  const LAND = 58, H = 480, FLIP0 = 46, FLIP1 = 55;
  const osc = (f0: number, f1: number, period: number, a: number, b: number, phase = 0, tail?: Key[]) => {
    const k: Key[] = [];
    for (let f = f0, i = 0; f <= f1; f += period / 2, i++) k.push({ f, v: (i + phase) % 2 ? b : a, ...(i ? { ease: "sine" } : {}) });
    return tail ? [...k, ...tail] : k;
  };
  const armTail: Key[] = [{ f: LAND + 3, v: 40, ease: "easeOutQuad" }, { f: LAND + 14, v: 0, ease: "smooth" }];
  clips.add("skyDive", {
    tracks: {
      rootY: [{ f: 0, v: H }, { f: LAND, v: 0, ease: "linear" }, { f: LAND + 3, v: -0.35, ease: "easeOutQuad" }, { f: LAND + 10, v: 0, ease: "backOut" }],
      torsoPitch: [...osc(0, 45, 9, 86, 74), { f: FLIP0, v: 80 }, { f: FLIP1, v: -6, ease: "easeInOutQuad" }, { f: LAND + 2, v: 22, ease: "easeOutQuad" }, { f: LAND + 12, v: 0, ease: "settle" }],
      headRoll: [...osc(0, 45, 7, -9, 9), { f: FLIP1, v: 0, ease: "smooth" }],
      headPitch: [...osc(0, 45, 11, -28, -12), { f: FLIP1, v: -12, ease: "smooth" }, { f: LAND + 2, v: 12, ease: "easeOutQuad" }, { f: LAND + 12, v: 0, ease: "smooth" }],
      "L.shoulderPitch": osc(0, 52, 8, 95, 165, 0, armTail),
      "R.shoulderPitch": osc(0, 52, 8, 95, 165, 1, armTail),
      "L.shoulderRoll": osc(0, 52, 6, 55, 100, 1, [{ f: LAND + 3, v: 70, ease: "easeOutQuad" }, { f: LAND + 14, v: 0, ease: "smooth" }]),
      "R.shoulderRoll": osc(0, 52, 6, 55, 100, 0, [{ f: LAND + 3, v: 70, ease: "easeOutQuad" }, { f: LAND + 14, v: 0, ease: "smooth" }]),
      "L.hipPitch": osc(0, 48, 7, -35, 20, 0, [{ f: FLIP1, v: 10, ease: "smooth" }, { f: LAND, v: 0, ease: "smooth" }]),
      "R.hipPitch": osc(0, 48, 7, -35, 20, 1, [{ f: FLIP1, v: 10, ease: "smooth" }, { f: LAND, v: 0, ease: "smooth" }]),
    },
  });
}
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
