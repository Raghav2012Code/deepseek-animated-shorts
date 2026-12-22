# DeepSeek Animated Shorts

**Free DeepSeek skill for viral animated story shorts, built for DeepSeek V4.1 Flash 1214.**

Make 55 to 70 second vertical shorts with 2D cartoon characters standing in a colourful 3D world: ink outlines, a painted town, lens blur, gliding cameras, voice narration, a synthesized march score and sound effects. Everything renders with three.js inside Remotion on your own PC. No AI video generator, no per-render credits.

Proven example: **The Bridge That Fell for a Song**, a 67 second short about the 1831 Broughton bridge and 74 soldiers who marched it down by walking in step.

Forked from `mromidev/claude-animated-shorts` and rebuilt for DeepSeek, not just renamed. Licensed under MIT-NC (MIT + NO CLAUDE), see `LICENSE`.

## Built for DeepSeek V4.1 Flash 1214

- **Model:** `deepseek-v4.1-flash` (OpenCode id `opencode-go/deepseek-v4.1-flash`). Native multimodal MoE, up to 1M token context shared across prompt, history, images, tool results and reasoning.
- **One agent does the whole loop.** The Claude original needed a separate verifier model. Here DeepSeek writes the code, renders stills, looks at the stills itself, scores them against the measured reports, fixes, and re-renders. No second model, no handoff.
- **Reasoning effort matched to the phase.** Script and shot planning at **high**, single file tweaks at **medium**, visual audit at **high**, final QA at **max**. Most of the accuracy gain is already there before max, at a fraction of the tokens. The full table is in `SKILL.md`.
- **1M context used on purpose.** Load the style bible and reports once, keep that prefix stable for cache hits, append scores to notes files instead of re-deriving them, and compact only near real pressure (around 80 percent used). DeepSeek retrieval holds deep into the window, so there is no reason to throw context away early.
- **Numbers over eyes.** Visual judgement is good but not perfect, so every claim needs a measurement: fixed frame stills, side-by-side sheets, and a frame-by-frame QA pass on the final render. The skill enforces that loop.

## What you get

| Path | What it is |
|---|---|
| `SKILL.md` | The skill: full pipeline, every rule and fix, final look values, and the DeepSeek model contract |
| `templates/bridge/` | Complete source of the proven bridge short: world, characters, ink, lens blur, grade, story and cameras |
| `templates/audio/` | Synthesized sound: SFX generators, march music, instruments, DSP, and the final mix with ducking and loudness |
| `templates/scripts/` | Stills renderer, side-by-side sheets, sandbox merge, shot extraction, frame-by-frame QA |
| `templates/opencode.example.jsonc` | Ready to merge OpenCode model block for DeepSeek V4.1 Flash |
| `references/STYLE_BIBLE.md` | Script and visual formula measured from 20 reference shorts |
| `references/reports/` | Seven measured reports: motion, depth, textures, characters, lighting, outlines, grade |
| `references/frames/` | 38 full-size reference frames (540x960) to compare your frames against |
| `references/sheets/` | 20 contact sheets, one per reference short, 60 frames each (1,200 frames) |

## Requirements

- **DeepSeek V4.1 Flash 1214** via OpenCode (`opencode-go/deepseek-v4.1-flash`), DeepSeek Harness, Pi, or any harness that reads `SKILL.md`. OpenCode is the primary target for this edition.
- **Node 20+**, **Python 3**, and **ffmpeg** on PATH.
- **Remotion project** with `@remotion/three`. Proven stack for the bridge template: Remotion 4.0.290, three 0.175, `@react-three/fiber` 9.1.2, `@react-three/postprocessing` 3.0.4, `postprocessing` 6.37.2, composition 1080x1920 at 30 fps.
- **Python packages** for the audio and QA scripts: `numpy`, `scipy`, `Pillow`.
- Disk: every Remotion bundle copies `public/` (about 1.3 GB) into temp. Point `SHORT_TMP` at a big drive, details under Environment variables.

## Install

The folder name must match the `name` field in `SKILL.md`: `deepseek-animated-shorts`.

**OpenCode, global (available in every project):**

```
git clone https://github.com/Raghav2012Code/deepseek-animated-shorts.git ~/.config/opencode/skills/deepseek-animated-shorts
```

On Windows: `git clone https://github.com/Raghav2012Code/deepseek-animated-shorts.git C:/Users/<you>/.config/opencode/skills/deepseek-animated-shorts`

**OpenCode, project local (only this repo):**

```
git clone https://github.com/Raghav2012Code/deepseek-animated-shorts.git .opencode/skills/deepseek-animated-shorts
```

**DeepSeek Harness and other `SKILL.md` aware agents:**

```
git clone https://github.com/Raghav2012Code/deepseek-animated-shorts.git .agents/skills/deepseek-animated-shorts
```

Global equivalent is `~/.agents/skills/deepseek-animated-shorts/`. This repo also ships a root `AGENTS.md`, so harnesses that read `AGENTS.md` find `SKILL.md` automatically. OpenCode also discovers `.claude/skills/` and `.agents/skills/` homes, but use the native OpenCode paths above.

**Model config.** Merge this into `~/.config/opencode/opencode.jsonc` (full file in `templates/opencode.example.jsonc`):

```jsonc
"model": "opencode-go/deepseek-v4.1-flash",
"providers": {
  "opencode-go": {
    "models": {
      "deepseek-v4.1-flash": {
        "settings": { "reasoningEffort": "high" }
      }
    }
  }
}
```

Leave temperature and top_p at your harness defaults. The numeric tables in `SKILL.md` are the precision source, tuning sampling will not fix a wrong number. Adjust `reasoningEffort` per phase instead, see the table in `SKILL.md`.

## Quickstart

1. Clone the skill into one of the install homes above.
2. Set the model block, and make sure Node, Python 3 and ffmpeg are on PATH.
3. In your Remotion project, copy `templates/bridge/` to `src/videos/<name>/`, copy `templates/scripts/` to `scripts/` and `templates/audio/` to `shorts/<name>/audio/`. Register a composition next to `BridgeShort` in `src/Root.tsx` and rename it for your short. The bridge names (`BridgeShort`, `BRIDGE_FRAMES`) belong to the proven example and stay stable on purpose.
4. Run OpenCode with DeepSeek V4.1 Flash and say:

   > Use the deepseek animated shorts skill and make a short about the Tay Bridge disaster.

5. DeepSeek follows `SKILL.md`: topic and sourced facts, script, voice and word timings, shot plan in `story.ts`, stills it views itself against `references/`, fixes, then the final 2K render and sound mix.

Typical costs: stills at 0.5 scale take a few seconds each after a roughly 40 second bundle. The final 2K render runs at about 4 fps, so a 67 second short is around 10 minutes of rendering. Film grain stays off, the reference measures none and it quadruples file size.

## How a short gets made

1. **Topic and facts.** One surprising true story with a visible physical cause, plus an everyday analogy.
2. **Script.** About 3.7 words per second, 55 to 70 seconds: hook, setting, escalation, snap, deadpan double line, explanation, consequence, callback.
3. **Voice.** `voice.wav` plus hand checked `words.json`. Every shot and sound is timed to those words.
4. **Shot plan.** `story.ts` holds shots, cameras, crossfades, kicks, depth of field and foreground props.
5. **World and characters.** `world.ts`, `build.ts`, `paint.ts` for the painted 3D town. `toon.ts`, `cast.ts`, `cardshade.ts` for the flat lit characters.
6. **Post.** Ink, lens blur, bloom, neutral tone mapping, grade, in that order. `Bridge.tsx`, `ink.ts`, `lensblur.ts`, `grade.ts`.
7. **Sound.** Synthesized SFX and an original score ducked under the voice, mixed to a fixed loudness target. Standard mix: music +3 dB, SFX -6 dB, voice unchanged.
8. **Look checks.** Render stills, build side-by-sides against reference frames, score colour, lighting, ink, textures, characters, depth and composition out of 10, fix, repeat.
9. **Final render and QA.** 1440x2560 export, muxed audio, then a frame-by-frame pass for black, white, frozen and pop frames plus loudness. The deep audit runs at max reasoning effort.

Full rules, final look values, gotchas and readability traps are in `SKILL.md`.

## Environment variables

| Var | Purpose | Legacy alias |
|---|---|---|
| `SHORT_ENTRY` | Entry point for stills renders (sandbox copies) | `BRIDGE_ENTRY` |
| `SHORT_COMP` | Composition id for stills (default `BridgeShort`) | `BRIDGE_COMP` |
| `SHORT_TMP` | Big drive temp folder for Remotion bundles | `REMOTION_TMP` |
| `CHROME_EXECUTABLE` | Browser exe for stills (default: auto detect, then common Chrome and Edge paths) | none |
| `REMOTION_PROJECT` | Project root for `bridge_merge.py` (default: current folder) | none |
| `SHORT_MAIN` | Main short folder for `bridge_merge.py` (default `src/videos/bridge`) | none |

Example, in bash: `export SHORT_TMP='D:/remotion-tmp'` before rendering. Old `BRIDGE_*` and `REMOTION_TMP` names keep working.

## Notes

- Set `SHORT_TMP` to a folder on a big drive. Every Remotion bundle copies `public/` (about 1.3 GB) into temp and never cleans it up. The bridge passes filled over 100 GB this way before the limit was added.
- Story, characters and voice should always be your own. Use the references for the look, not the content. Reference frames are for style study only, never upload or publish them.
- No captions or labels in the video by default. English only. One steady voice tone.

## Credits and license

Forked from `mromidev/claude-animated-shorts` by Mr omi, rebranded and re-tailored for DeepSeek. This edition is licensed under MIT-NC (MIT + NO CLAUDE, `LicenseRef-MITNC-1.0`), see `LICENSE`. Copyright (c) 2026 Raghav Krishna. The upstream MIT notice is preserved in git history.
