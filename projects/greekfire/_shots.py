# ==== greekfire: extra scenes/assets, then one S(...) per shot, cued on word indices from words.json
# copy patterns from projects/lightning/_shots.py and projects/glass/make_story.py

story = {"audio": "audio/greekfire.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
