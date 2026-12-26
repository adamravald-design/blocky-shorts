// Data contract for characters (cast.json). Shared by the browser engine and the Node validator.
import { z } from "zod";

const hex = z.string().regex(/^#[0-9a-fA-F]{6}$/, "expected a #rrggbb colour");
export const HAIR_STYLES = ["sidePart", "bob", "long", "ponytail", "tufts", "bun", "curly", "spikyTop", "bald", "beanie", "rainHat", "crown", "helmet", "turban", "tonsure", "chefHat", "topHat"] as const;

const torso = z.discriminatedUnion("kind", [
  z.object({ kind: z.literal("plain"), color: hex }).strict(),
  z.object({ kind: z.literal("varsity"), color: hex, strip: hex, trim: hex.optional() }).strict(),
  z.object({ kind: z.literal("stripes"), color: hex, color2: hex, bands: z.number().int().min(2).max(12).optional() }).strict(),
  z.object({ kind: z.literal("plaid"), color: hex, color2: hex }).strict(),
  z.object({ kind: z.literal("coat"), color: hex, trim: hex }).strict(),
  /** pullover hoodie: hood on the back, drawstrings, kangaroo pocket, ribbed hem; logo = lowercase wordmark on the chest */
  z.object({ kind: z.literal("hoodie"), color: hex, logo: z.string().max(8).optional(), logoColor: hex.optional(), trim: hex.optional(), logoStyle: z.enum(["clean", "brand"]).optional(), accent: hex.optional() }).strict(),
]);

export const characterDef = z.object({
  skin: hex,
  hair: z.object({ style: z.enum(HAIR_STYLES), color: hex }).strict(),
  outfit: z.object({
    torso,
    sleeves: z.object({ color: hex, length: z.number().min(0).max(1).optional(), cuff: hex.optional(), rib: hex.optional() }).strict().optional(),
    /** baggy: loose gym joggers (deeper legs, creases, tight ankle cuffs) over chunky sneakers (shoes = upper, sole) */
    legs: z.object({ color: hex, length: z.number().min(0).max(1).optional(), shoes: hex.optional(), baggy: z.boolean().optional(), cuff: hex.optional(), sole: hex.optional() }).strict(),
    /** a satchel on a strap across the chest (left shoulder to right hip) */
    bag: z.object({ color: hex, strap: hex.optional() }).strict().optional(),
    /** work apron over the front of the lower torso and thighs (smiths, cooks) */
    apron: z.object({ color: hex, strap: hex.optional() }).strict().optional(),
    /** a monk's habit: cowl on the shoulders, a rope belt with a hanging end, a wide robe to the ankles that swings with the legs */
    habit: z.object({ color: hex, cord: hex.optional() }).strict().optional(),
    /** a cloth sash round the waist (kimono belt) */
    sash: z.object({ color: hex }).strict().optional(),
    /** a cloth band round the forehead, knot at the back (hachimaki) */
    headband: z.object({ color: hex }).strict().optional(),
    scarf: z.object({ color: hex, stripe: hex.optional() }).strict().optional(),
  }).strict(),
}).strict();

export const castFile = z.record(z.string().regex(/^[a-z][a-zA-Z0-9_]*$/), characterDef);
export type CharacterDef = z.infer<typeof characterDef>;
export type CastFile = z.infer<typeof castFile>;
