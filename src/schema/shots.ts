// Data contract for a video's shots (shots.json). An agent authors this file; it never edits engine code.
// Frames inside a shot are local (0 = the shot's first frame). Camera keys may start before 0 so that a whip-in is
// already moving on the first frame.
import { z } from "zod";
import { castFile } from "./cast";

const v3 = z.tuple([z.number(), z.number(), z.number()]);
const camKey = z.object({ f: z.number(), pos: v3, target: v3, ease: z.string().optional() }).strict();
const shake = z.object({
  f0: z.number(), f1: z.number(), ampDeg: z.tuple([z.number(), z.number()]),
  mode: z.enum(["alt", "random"]).optional(), decay: z.number().optional(), bursts: z.number().optional(),
}).strict();

export const actorSpec = z.object({
  /** key in the cast file */
  character: z.string(),
  pos: z.tuple([z.number(), z.number()]), // x, z on the ground
  /** height of the floor under the feet (default 0): upper storeys, a stage, a deck */
  y: z.number().optional(),
  yaw: z.number().optional(), // degrees; 0 faces +Z
  /** size of the figure (1 = normal): a giant */
  scale: z.number().min(0.2).max(8).optional(),
  /** tip the whole figure about its feet, degrees: + = forward onto its face, - = onto its back; 180 = hanging head down */
  lean: z.number().min(-180).max(180).optional(),
  /** hanging or straining: the whole figure swings about its feet, [degrees, frames per swing, decay in frames (0 = none), degrees that stay] */
  swing: z.array(z.number()).min(2).max(4).optional(),
  /** clips layered in start order: a later clip overrides the channels it animates */
  clips: z.array(z.object({ clip: z.string(), at: z.number() }).strict()).optional(),
  /** face decal swaps: the expression shown from local frame f on */
  faces: z.array(z.object({ f: z.number(), v: z.string() }).strict()).optional(),
  /** climbing: height above the floor at local frames [[f, y], ...], linear in between. The climb clip steps in time with the height covered */
  rise: z.array(z.tuple([z.number(), z.number()])).optional(),
  /** travel across the ground: positions at local frames (linear in between). Walk and run clips step in time with the distance covered */
  path: z.array(z.object({ f: z.number(), pos: z.tuple([z.number(), z.number()]) }).strict()).optional(),
  /** local frame ranges in which this character is speaking: the mouth moves */
  talk: z.array(z.tuple([z.number(), z.number()])).optional(),
  /** where the eyes look, as an offset of the pupils (x: + = to the viewer's right, y: + = down; about -0.05..0.05) */
  look: z.tuple([z.number(), z.number()]).optional(),
  /** false = never blink (default: blinks every 2.5 to 4 seconds) */
  blink: z.boolean().optional(),
  contactShadow: z.number().min(0).max(1).optional(),
  /** flying gear on the limbs: a feathered wing along each arm and a small one on each foot; tail = colour of a plane's tail behind the feet */
  wings: z.object({ span: z.number().min(1).max(12), color: z.string().optional(), color2: z.string().optional(), arm: z.string().optional(), feet: z.boolean().optional(), tail: z.string().optional(), show: z.tuple([z.number(), z.number()]).optional() }).strict().optional(),
  /** item carried in the right hand */
  prop: z.enum(["spear", "katana", "hammer", "bread", "mug", "torch", "crutches", "pan"]).optional(),
  propColor: z.string().optional(),
  /** katana / hammer: degrees the item leans down along the arm from straight-forward (default katana 58, hammer 34) */
  propAngle: z.number().optional(),
  /** carried by a creature: hanging from its teeth ("mouth") or riding on its back. vfx = index in the shot's vfx, at = where on it (mouth: in the head's own directions; back: from the shoulders), grip = height on the body that is held, on = local frames */
  carried: z.object({ vfx: z.number().int(), part: z.enum(["mouth", "back"]), at: v3.optional(), grip: z.number().optional(), on: z.tuple([z.number(), z.number()]).optional(), tip: z.number().optional() }).strict().optional(),
  propUntil: z.number().optional(),   // local frame the held prop leaves the hand
  show: z.tuple([z.number(), z.number()]).optional(),   // local frames the actor is there at all (snatched away)
  tint: z.object({ color: z.string(), keys: z.array(z.array(z.number())) }).optional(),   // the face turns this colour: keys [[frame, 0..1], ...]
}).strict();

export const shotSpec = z.object({
  id: z.string(),
  frames: z.number().int().positive(),
  set: z.string(),
  setParams: z.record(z.unknown()).optional(),
  look: z.string(),
  actors: z.array(actorSpec),
  camera: z.object({ fov: z.number().min(10).max(100).optional(), keys: z.array(camKey).min(1), shake: z.array(shake).optional(), roll: z.number().optional(), fly: z.boolean().optional(),
    /** depth of field: blur far from the focus point (default: the camera target). aperture = blur of distant things (0.004–0.02) */
    dof: z.object({ aperture: z.number().min(0).max(0.1), maxblur: z.number().min(0).max(0.1).optional(), at: v3.optional() }).strict().optional() }).strict(),
  /** where the sun's shadow box sits and how wide it is (studs). Default: around the first actor, 14 studs */
  shadow: z.object({ focus: v3, extent: z.number().positive() }).strict().optional(),
  /** effects: { type: "embers" | "flame" | "fireballs" | "rain" | "steam" | "water", ...parameters } */
  vfx: z.array(z.object({ type: z.string() }).passthrough()).optional(),
  crowds: z.array(z.object({
    palette: z.enum(["fire", "water", "egypt", "han", "byz", "arab", "sea", "winter", "market"]), count: z.number().int().min(1).max(2000), area: z.tuple([z.number(), z.number(), z.number(), z.number()]),
    facing: z.number().optional(), cheer: z.number().min(0).max(1).optional(), spears: z.number().min(0).max(1).optional(), seed: z.number().optional(),
    mood: z.string().optional(), walk: z.number().min(0).max(1).optional(), walkDir: z.number().optional(), bothWays: z.boolean().optional(), speed: z.number().optional(), run: z.boolean().optional(),
    march: z.boolean().optional(), stride: z.number().positive().optional(), hold: z.number().optional(), lean: z.number().optional(), gap: z.number().positive().optional(),
    /** standers in tidy ranks this many across (a crew on a deck, a guard): nobody can touch anybody */
    ranks: z.number().int().positive().optional(),
    /** exact places [x, z, degrees], one per member */
    spots: z.array(z.tuple([z.number(), z.number(), z.number()])).optional(),
  }).strict()).optional(),
  /** the ground breathes and tilts with everything on it: amp studs, period frames, keys [[f, y, degrees about x, degrees about z], ...] (vfx/giant.ts) */
  heave: z.object({ amp: z.number().optional(), period: z.number().optional(), phase: z.number().optional(), keys: z.array(z.tuple([z.number(), z.number(), z.number(), z.number()])).optional() }).strict().optional(),
  /** per-shot overrides of the look preset (merged per top-level key: sky, fog, lights, post) */
  lookOverrides: z.record(z.unknown()).optional(),
  /** slow motion / speed ramps: [[local frame, rate], ...] from that frame on, the shot's own time runs at rate
   *  (0.25 = quarter speed, 1 = normal). Voice and captions keep real time. */
  speed: z.array(z.tuple([z.number(), z.number().min(0).max(4)])).optional(),
  /** "auto" (default) blurs frames where the camera turns or travels fast; "off"; or explicit local frame ranges */
  motionBlur: z.union([z.literal("auto"), z.literal("off"), z.array(z.tuple([z.number(), z.number()]))]).optional(),
  /** touches that are the point of the shot, for the no-trespassing check (scripts/collide.ts): pairs of name substrings
   *  as the report prints them, e.g. [["kit", "JUG"]]. Prefer fixing the placement; use this only for a deliberate contact */
  allowTouch: z.array(z.tuple([z.string(), z.string()])).optional(),
  /** local frame shown on the shot's first frame (default 0). Storyboards use it to show one chosen frame per shot */
  startAt: z.number().optional(),
}).strict();

export const shotsFile = z.object({ fps: z.literal(30), width: z.number().int(), height: z.number().int(), shots: z.array(shotSpec).min(1),
  /** the characters of this video (same format as cast.json); optional */
  cast: castFile.optional() }).strict();
export type ShotSpec = z.infer<typeof shotSpec>;
export type ShotsFile = z.infer<typeof shotsFile>;
