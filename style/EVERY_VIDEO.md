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
