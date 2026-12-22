# Writes shots.json (shot frame ranges, crossfade windows, flash) from story.ts for scripts/short_qa.py.
# Usage: python scripts/bridge_shots.py [story.ts path] [shots.json path]
# Defaults: src/videos/bridge/story.ts -> out/bridge/shots.json
import json, os, re, sys

story_path = sys.argv[1] if len(sys.argv) > 1 else "src/videos/bridge/story.ts"
out_path = sys.argv[2] if len(sys.argv) > 2 else "out/bridge/shots.json"
src = open(story_path, encoding="utf-8").read()
total_m = re.search(r"TOTAL = (\d+)", src)
if not total_m:
    raise SystemExit(f"TOTAL not found in {story_path}")
shots = [{"id": int(i), "a": int(a), "b": int(b) if b != "TOTAL" else int(total_m.group(1))}
         for i, a, b in re.findall(r"\{ id: (\d+), a: (\d+), b: (\w+),", src)]
xfade_m = re.search(r"XFADE[^=]*= \{([^}]*)\}", src)
if not xfade_m:
    raise SystemExit(f"XFADE not found in {story_path}")
xf = {int(k): int(v) for k, v in re.findall(r"(\d+): (\d+)", xfade_m.group(1))}
flash_m = re.search(r"FLASH_AT = (\d+)", src)
if not flash_m:
    raise SystemExit(f"FLASH_AT not found in {story_path}")
flash = int(flash_m.group(1))
xfade = [[s["a"] - xf[s["id"]] // 2, s["a"] + xf[s["id"]] // 2] for s in shots if s["id"] in xf]
# planned hard cuts inside shots, and 7-frame flip kicks (SNAP / DROP1 / hammer blows)
cuts = [[int(f), int(f)] for f in re.findall(r"\{ f: (\d+), cut: true", src)]
consts = {k: float(v) for k, v in re.findall(r"(SNAP|DROP0|DROP1) = ([\d.]+)", src)}
kicks = []
m = re.search(r"const KICKS[^=]*= \[(.*?)\];", src, re.S)
if m:
    for t0, _ in re.findall(r"\[([\w.]+), ([\d.]+)\]", m.group(1)):
        f0 = round((consts[t0] if t0 in consts else float(t0)) * 30)
        kicks.append([f0, f0 + 8])
os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
json.dump({"shots": shots, "xfade": xfade, "flash": [flash, flash + 4], "planned": cuts + kicks}, open(out_path, "w"), indent=1)
print(len(shots), "shots", xfade, flash, "cuts", [c[0] for c in cuts], "kicks", kicks, "->", out_path)
