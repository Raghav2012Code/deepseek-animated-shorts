# DeepSeek Animated Shorts

The free DeepSeek skill for making viral animated story shorts, tailor made for **DeepSeek V4.1 Flash 1214** (`opencode-go/deepseek-v4.1-flash` in OpenCode). Forked from `mromidev/claude-animated-shorts` and rebuilt around how DeepSeek actually works best: one long-horizon multimodal agent that writes the code, renders stills, looks at them itself, scores them, and fixes them, all inside a 1M token context.

It makes 55-70 s vertical animated story shorts: 2D characters in a colourful 3D world, with ink outlines, a painted town, lens blur, gliding cameras, a march score and sound effects. Everything is rendered with three.js inside Remotion on your own PC, with no AI video generator.

Proven on **The Bridge That Fell for a Song**, a 67 s short about the 1831 Broughton bridge.

## Why this edition is DeepSeek shaped

- **One agent, full loop.** The original needed a separate verifier model. DeepSeek V4.1 Flash 1214 is natively multimodal, so the same agent renders stills, reads the images, scores them against the measured reports, and iterates. No second model, no handoff notes.
- **1M token context, used on purpose.** The skill tells the model to load the style bible and reports up front, keep a stable prompt prefix for cache hits, append findings to notes files instead of re-deriving them, and only compact near real context pressure.
- **Reasoning effort matched to the phase.** Script and shot planning run in the 60 to 80 effort band where most of the accuracy lives, and the final audit can go to max effort. The `SKILL.md` gives the table.
- **Harness neutral plumbing.** Install paths, env vars and scripts use OpenCode and generic agent conventions (`.opencode/skills/`, `.agents/skills/`, `AGENTS.md`), with no Claude Code paths, no `SendMessage` style tools, and no hardcoded browser path.

## What's inside

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: the full pipeline, every rule, every fix, the final look values, and the DeepSeek working rules |
| `templates/bridge/` | The full source of the bridge short (the proven example): world, characters, ink, lens blur, grade, story/camera |
| `templates/audio/` | The synthesized sound: SFX, march music, the mix with ducking and loudness |
| `templates/scripts/` | Stills renderer, side-by-side sheets, sandbox merge, shot extraction and frame-by-frame QA helpers |
| `references/STYLE_BIBLE.md` | The script and visual formula measured from 20 reference shorts |
| `references/reports/` | Seven measured reports: motion, depth, textures, characters, lighting, outlines, grade |
| `references/frames/` | 38 full-size reference frames (540x960) to compare your frames against |
| `references/sheets/` | 20 contact sheets, one per reference short, 60 frames each (1,200 frames) |

## Install

Pick one home for the skill folder. The folder name must match the `name` field in `SKILL.md` (`deepseek-animated-shorts`).

**OpenCode, global (every project):**
```
git clone https://github.com/Raghav2012Code/deepseek-animated-shorts.git ~/.config/opencode/skills/deepseek-animated-shorts
```
On Windows that is `C:\Users\<you>\.config\opencode\skills\deepseek-animated-shorts`. Clone it there directly, or clone anywhere and copy the folder in.

**OpenCode, project local (one repo):**
```
git clone https://github.com/Raghav2012Code/deepseek-animated-shorts.git .opencode/skills/deepseek-animated-shorts
```

**DeepSeek Harness or other `SKILL.md` aware agents:** clone into `.agents/skills/deepseek-animated-shorts/` in your project (or `~/.agents/skills/deepseek-animated-shorts/` globally). This repo also ships an `AGENTS.md` that points any harness at `SKILL.md`.

You need [Remotion](https://www.remotion.dev/) with `@remotion/three`, plus Node 20+, Python 3 and ffmpeg. The proven stack for the bridge template is Remotion 4.0.290, three 0.175, `@react-three/fiber` 9.1.2, `@react-three/postprocessing` 3.0.4 and `postprocessing` 6.37.2, composition 1080x1920 at 30 fps. Audio scripts need `numpy`, `scipy` and `Pillow`.

Recommended OpenCode model block (see `templates/opencode.example.jsonc`):
```jsonc
"model": "opencode-go/deepseek-v4.1-flash"
```
with `reasoningEffort` set to `high` for the `deepseek-v4.1-flash` model settings. Leave sampling at your harness defaults. The numeric tables in `SKILL.md` are the precision source, not sampling tweaks.

Then say, for example: *"Use the deepseek animated shorts skill and make a short about the Tay Bridge disaster."*

DeepSeek then follows `SKILL.md`: topic and facts, then script, then voice, then the shot plan in `story.ts`, then stills which it views itself, then renders. You get the final 2K render and sound mix.

## Notes

- Set `SHORT_TMP` (legacy alias `REMOTION_TMP`) to a folder on a big drive. Every Remotion bundle copies `public/` (about 1.3 GB) into the temp folder.
- Copy `templates/bridge/` to `src/videos/<name>/` in your Remotion project and rename the composition when you start a new short. The bridge names (`BridgeShort`, `BRIDGE_FRAMES`) belong to that proven example and are kept stable on purpose.
- Story, characters and voice should always be your own. Use the references for the look, not the content.

## License

The code and docs are MIT (see `LICENSE`), carried over from the upstream project. The reference frames are included for style study only.
