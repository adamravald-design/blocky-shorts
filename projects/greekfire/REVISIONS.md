# greekfire revisions
v1 (cloud run 50839943435): pulse 3/7. PASS wpm 197, blown 1.0 %, loudness -14.0 LUFS / -1.6 dBTP (after master.sh).
FIX talk share 0.79 (voice made before TIGHT=0.20 became default), cuts/min 18 measured (night shots under-detect; 13 shots + skyfall),
dark seconds (night world by design; the landing seconds 4-10 are the darkest).
Scores /10: look 7, motion 7, pace 6, captions 8, sound 8, story 8.
Biggest gap for the next video: night worlds read dark on a phone. Next world: dusk/day, or lift night grade gamma so luma stays > 45.

v2 stills only (2026-12-21, no full render): "premium" look test against the SensBlox short 94Vk_o0FM-o (4 public frames; full video not measured).
Gap -> change: no sky light or reflections -> look.env; razor-sharp boxes -> look.bevel; flat clouds -> sky.cumulus; bare deck -> gold rails, banners,
crates, barrels, rope; Klerk missing from the ending -> front-facing outro; landing too dark -> sunset / daylight looks.
Tried and dropped: ink outlines + paint filter (the reference has neither, close up), toneMapping "neutral" (turned the fire pink).
Result, average of frames 140/430/525/940: brightness 18 % -> 41 % (sunset) / 46 % (day), reference 46 %; edge detail 1.1 % -> 2.0 / 2.2 %, reference 4.9 %.
Correction to v1: Klerk was missing from the outro and lost in the dark at the landing; v1 should not be posted.
Still open: twice the detail (foreground, crowds), stair-stepped sails, shots 2-4, 6, 8-12 not checked in the new look, collision check on the new props.
