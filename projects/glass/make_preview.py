import json
INT = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.9},
                  "key": {"color": "#fff0dc", "intensity": 1.8, "from": [0.5, 0.8, 0.7], "shadow": True}}}
def cam(p0, t, push=0.18):
    p1 = [t[i] + (p0[i]-t[i])*(1-push) for i in range(3)]
    return {"fov": 47, "keys": [{"u": 0, "pos": p0, "target": t}, {"u": 1, "pos": p1, "target": t, "ease": "linear"}]}
shots = [
 {"id": "1_sand", "cue": 0, "set": "tabletPlaza", "look": "DAY_SUN",
  "lookOverrides": {"fog": {"color": "#c4d2ec", "density": 0.004}},
  "actors": [{"character": "kit", "pos": [-1.2, 0], "yaw": 15, "talk": True,
              "clips": [{"clip": "reachForward", "word": 13}],
              "faces": [{"f": 0, "v": "neutralTalk"}, {"word": 13, "v": "bigHappy"}], "look": [0.03, 0.02]}],
  "vfx": [{"type": "props", "items": [
      {"shape": "cyl", "pos": [2.2, 0.5, 0.8], "size": [1.8, 1.0], "color": "#e3c48c"},
      {"shape": "cyl", "pos": [2.2, 1.15, 0.8], "size": [1.1, 0.5], "color": "#d9b97e"},
      {"shape": "box", "pos": [-5.5, 0.6, -3], "size": [1.4, 1.2, 1.4], "color": "#8a6a48"}]}],
  "camera": cam([2.0, 4.3, 12.0], [0.3, 3.7, 0])},
 {"id": "2_campfire", "cue": 32, "set": "nightField", "look": "NIGHT_EMBER",
  "lookOverrides": {"lights": {"hemi": {"sky": "#8a5a50", "ground": "#2a1410", "intensity": 1.1}, "key": {"color": "#ffd8c0", "intensity": 1.6, "from": [0.6, 0.6, 0.8], "shadow": True}}},
  "actors": [{"character": "kit", "pos": [-2.2, 0], "yaw": 35, "talk": True,
              "faces": [{"f": 0, "v": "neutralTalk"}, {"word": 52, "v": "deadpan"}]}],
  "vfx": [{"type": "flame", "pos": [1.6, 0.7, 0.6], "size": 2.4, "light": 9},
          {"type": "embers", "count": 160, "box": [8, 10, 8], "centre": [1.6, 5, 0.6], "size": 0.15},
          {"type": "props", "items": [
             {"shape": "cyl", "pos": [1.6, 0.25, 0.6], "size": [1.3, 0.5], "color": "#e3c48c"},
             {"shape": "box", "pos": [1.0, 0.2, 1.4], "size": [1.6, 0.3, 0.3], "color": "#5a3a22", "rotY": 30},
             {"shape": "box", "pos": [2.2, 0.2, 1.4], "size": [1.6, 0.3, 0.3], "color": "#5a3a22", "rotY": -30}]}],
  "camera": cam([1.2, 4.2, 11.5], [-0.4, 3.6, 0])},
 {"id": "3_furnace", "cue": 73, "set": "kitchen", "setParams": {"chairs": []}, "look": "INTERIOR_NEUTRAL",
  "lookOverrides": INT, "shadow": {"focus": [-4, 3, -3], "extent": 26},
  "actors": [{"character": "kit", "pos": [-4, -3], "yaw": 40, "talk": True,
              "faces": [{"f": 0, "v": "neutralTalk"}, {"word": 79, "v": "bigHappy"}]}],
  "vfx": [{"type": "props", "items": [
             {"shape": "box", "pos": [-8.5, 2.5, -8.5], "size": [4.5, 5, 3.5], "color": "#4a4440"},
             {"shape": "box", "pos": [-8.5, 2.2, -6.7], "size": [2.2, 1.6, 0.2], "color": "#ff7a1a", "glow": 2.2},
             {"shape": "cyl", "pos": [-1.6, 3.6, -3.6], "size": [0.9, 0.5], "color": "#ff9a2a", "glow": 2.5}]},
          {"type": "flame", "pos": [-8.5, 2.2, -6.5], "size": 1.4, "light": 7}],
  "camera": cam([9.0, 4.5, 2.5], [-3.0, 4.0, -3.4])},
 {"id": "4_rain", "cue": 88, "set": "waterStreet", "look": "RAIN_OVERCAST",
  "actors": [{"character": "kit", "pos": [-3.5, -2], "yaw": 25, "talk": True, "look": [0.02, 0.04],
              "faces": [{"f": 0, "v": "worried"}, {"word": 96, "v": "hollowShock"}]}],
  "vfx": [{"type": "rain", "count": 2600, "box": [24, 20, 14], "centre": [-2, 8, 0]},
          {"type": "props", "items": [
             {"shape": "box", "pos": [-0.8, 0.12, -0.8], "size": [1.6, 0.25, 1.2], "color": "#9fd8e0", "glow": 0.4}]},
          {"type": "steam", "pos": [-0.8, 0.4, -0.8], "count": 20, "size": 0.8, "opacity": 0.5}],
  "camera": cam([1.5, 4.2, 11.0], [-2.6, 3.4, -1.5])},
 {"id": "5_lightning", "cue": 146, "set": "nightField", "look": "NIGHT_EMBER",
  "lookOverrides": {"lights": {"hemi": {"sky": "#5a6a9a", "ground": "#1a1a2a", "intensity": 1.2}, "key": {"color": "#c8d8ff", "intensity": 2.2, "from": [0.4, 0.9, 0.6], "shadow": True}}},
  "actors": [{"character": "kit", "pos": [0, 0], "yaw": 180, "faces": [{"f": 0, "v": "hollowShock"}]}],
  "vfx": [{"type": "cloud", "pos": [-4, 26, -40], "size": 15, "dark": 0.9, "rain": 1.2, "glow": 0.22},
          {"type": "props", "items": [
             {"shape": "box", "pos": [-4, 12, -40], "size": [0.6, 22, 0.6], "color": "#e8f2ff", "glow": 4, "rotZ": 8}]},
          {"type": "embers", "count": 120, "box": [10, 3, 10], "centre": [-4, 1, -40], "size": 0.2}],
  "camera": cam([3, 2.4, 9], [-3, 8, -40], 0.1), "sound": "hit"},
]
json.dump({"audio": "audio/glass.wav", "names": [], "sfx": [], "shots": shots}, open("story.json", "w"), indent=1)
print("ok")
