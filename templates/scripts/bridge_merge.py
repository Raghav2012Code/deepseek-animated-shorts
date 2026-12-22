# Merge the look sandboxes back into the main short folder, by owned files.
# Backs up main first (backup/bridge_<time>/), copies each sandbox's owned files, reports which owned files are
# missing or unchanged. Usage: python scripts/bridge_merge.py [cam,world,char,post]
# Project root: REMOTION_PROJECT env var, else the current folder. Main folder: SHORT_MAIN
# (default src/videos/bridge), sandboxes live next to it as <main>_<box>.
import os, shutil, sys, time, filecmp

ROOT = os.environ.get("REMOTION_PROJECT") or os.getcwd()
MAIN = os.environ.get("SHORT_MAIN") or os.path.join(ROOT, "src/videos/bridge")
OWN = {  # round 2 ownership (round 1: world also owned paint/build, post owned grade)
    "cam": ["story.ts"],
    "world": ["world.ts", "lights.ts", "shade.ts", "grade.ts"],
    "mat": ["paint.ts", "build.ts"],
    "char": ["toon.ts", "cast.ts", "cardshade.ts"],
    "post": ["ink.ts", "Bridge.tsx", "lensblur.ts"],
}
which = sys.argv[1].split(",") if len(sys.argv) > 1 else list(OWN)
unknown = [b for b in which if b not in OWN]
if unknown:
    print(f"unknown sandbox(es): {', '.join(unknown)}; known: {', '.join(OWN)}")
    sys.exit(2)
if not os.path.isdir(MAIN):
    print(f"main folder not found: {MAIN} (set REMOTION_PROJECT or SHORT_MAIN)")
    sys.exit(2)
bak = os.path.join(ROOT, "backup", time.strftime("bridge_%Y%m%d_%H%M%S"))
shutil.copytree(MAIN, bak)
print("backup ->", bak)
base = os.path.basename(os.path.normpath(MAIN))
parent = os.path.dirname(MAIN)
for box in which:
    src = os.path.join(parent, f"{base}_{box}")
    if not os.path.isdir(src):
        print(f"  {box}: sandbox folder missing ({src}, skipped)")
        continue
    for f in OWN[box]:
        a, b = os.path.join(src, f), os.path.join(MAIN, f)
        if not os.path.exists(a):
            print(f"  {box}: {f} not in sandbox (skipped)")
            continue
        if os.path.exists(b) and filecmp.cmp(a, b, shallow=False):
            print(f"  {box}: {f} unchanged")
            continue
        shutil.copy2(a, b)
        print(f"  {box}: {f} -> main")
