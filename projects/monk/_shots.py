# ==== monk: extra scenes/assets, then one S(...) per shot, cued on word indices from words.json
# look and motion: style/PREMIUM_SKILLSET.md. Copy patterns from projects/greekfire, projects/premiumtest, projects/motiontest
# D = PREMIUM("desert", "day")   # colour script: main colours ..., accent ...

story = {"audio": "audio/monk.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w"), indent=1)
print(f"{len(shots)} shots written")
