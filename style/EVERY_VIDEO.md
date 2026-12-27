# Every video, every time: what our research taught us (owner, 2026-12-27: "keep everything in mind every time")
Go through this page at the script, at the voice, at the shots and before the final render. Write in STATUS.md what is not ticked and why.

**Idea and script** (STORYTELLING.md)
- [ ] The rule puts a person on the spot, in the first sentence. A ten-year-old can repeat it.
- [ ] Transcripts of the nearest videos read BEFORE the idea is pitched: not taken.
- [ ] Real danger seen by 0:12. One loved person with one habit by 0:45. One line that comes back three times and changes meaning.
- [ ] It comes for them at ~37 %, the truth at ~58 %, the hardest moment at ~74 %. The hero wins with the rule itself. Small, concrete last line.
- [ ] Scary first, then warm, happy ending. 2:00-2:30. Title under 50 characters, no creature in it.

**Voice: the faster words**
- [ ] 3.3-3.8 words a second, joined sentences, pauses only before a hit: `scripts/told_fast.py projects/<ep>`. One take is tested first; the voice itself stays the same.

**Pictures**
- [ ] First frame stops the thumb: the camera already moves, one caption word, Klerk's face big when he is in it.
- [ ] The hook shows the danger, not the monster (sound -> sign -> fingers -> face). The monster is detailed and haunting, the people are simple toys.
- [ ] A new, big, living world. Something to see on every line. No shot changes before the line is said (`scripts/pace.py`).

**Animation** (motion_study_2026-12-25.md, the project's ANIMATION.md)
- [ ] Wind-up 0.15-0.2 s before every big action, a soft stop, something happens after every hit.
- [ ] Head first, then body, then arm. Faces change on the word. Nobody is ever frozen.
- [ ] Feet do not slide (`scripts/motion_check.py`), hands hold what they carry, nothing goes through anything (`scripts/collide.sh`).
- [ ] The camera nearly always moves and pushes in on a discovery.
- [ ] Every big action was shown to the owner as a moving clip first.

**Sound**: one sound per action, on its frame. Klerk screams with his own voice. No music.

**After**: 48 h numbers in videos.csv, and what we learned goes into this page.

## Camera (measured on a 11.5M video, 2026-12-27; see style/reference_wqS5del6NU0.md)
- [ ] The camera flies between the things the voice names: drift 0.3-1.5 s, fly 0.3-0.8 s, slow down, cut on the calm.
- [ ] About one shot per 3 s, each with 2-5 things to see; at least five flights through or past something (door, window, tower, wall).
- [ ] `scripts/camera_check.py` on the motion test: median at least 0.6, fast 15-25 %, still under 15 %.
- [ ] The path of the camera goes through nothing solid.
- [ ] No body turns round in under about 8 frames, above all where a run or walk ends (fault in `lumi` at 41 s).
- [ ] Every shot: at least two things in the surroundings react to the spoken line, on the word (style/reference_kingdoms.md).
