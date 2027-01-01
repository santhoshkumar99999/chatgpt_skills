# Epic Mythology Animation Studio

[![Validate and render V2](https://github.com/santhoshkumar99999/chatgpt_skills/actions/workflows/validate.yml/badge.svg?branch=studio-v2-stable)](https://github.com/santhoshkumar99999/chatgpt_skills/actions/workflows/validate.yml)
[Download v2.0.0](https://github.com/santhoshkumar99999/chatgpt_skills/releases/tag/v2.0.0) · [Validation notes](VALIDATION.md) · [Art direction](epic-mythology-animation/references/second_pass.md)

A personal Codex skill and a local Python renderer for Indian epic storytelling. Codex develops the screenplay and shot list. Skia draws the articulated puppets and layered sets. FFmpeg encodes the animation and synchronized effects.

## V3 example · The Sky Messenger

![Arka opens his palm and a golden bird takes flight above a moonlit river](review/messenger.jpg)

An eight-second performance continues across four shots. Arka shifts his weight and opens his hand. The bird lifts off at 4.5 seconds, leaving a trail of sparks. The moon, reflections, temple skyline and foreground bells move at different depths. The portrait version has its own camera path.

[Edit the scene](epic-mythology-animation/examples/messenger.json) · [Timing and controls](epic-mythology-animation/references/flight.md) · [Run validation](https://github.com/santhoshkumar99999/chatgpt_skills/actions/workflows/studio-v3.yml)

After installing the dependencies, run these from the repository root.

```sh
python epic-mythology-animation/scripts/studio.py out/sky --preview
python epic-mythology-animation/scripts/studio.py out/sky
python epic-mythology-animation/scripts/studio.py out/short --format vertical
```

Open `out/sky/final/film.mp4` and `out/short/final/film.mp4`. Use `--story path/to/story.json` on the first run for a different project. Edit the resulting story.json for subsequent renders. The command preserves those edits and rejects conflicting creation flags.

## Earlier work

![Four storyboard frames showing the temple, the warrior waking, the sword lift and the final reveal](Landscape/storyboard.jpg)

## V2 example films

| Film | Format | Performance |
| --- | --- | --- |
| [The Awakening of the Divine Warrior](https://github.com/santhoshkumar99999/chatgpt_skills/releases/download/v2.0.0/film_v2.mp4) | 1920 × 1080 · 15 s · 360 frames | Arka opens his eyes, lifts a curved sword and holds the pose before the temple. |
| [The Lamp Keeper](https://github.com/santhoshkumar99999/chatgpt_skills/releases/download/v2.0.0/vertical_test.mp4) | 1080 × 1920 · 3 s · 72 frames | The same warrior lowers the blade and looks toward a lamp in a separately staged portrait shot. |

Both are H.264 MP4s at 24 fps with BT.709 colour and 48 kHz AAC audio. [Compare the original and revised films](https://github.com/santhoshkumar99999/chatgpt_skills/releases/download/v2.0.0/side_by_side.mp4) with the first version on the left and V2 on the right.

## Features

- Use editable pose tracks for breathing, gaze, anticipation, grip, wrist angle and recovery. The arm solver keeps the hand attached to the hilt.
- Reuse a character ID, palette, layer attachments and approved file hashes across episodes.
- Keyframe depth, focus, parallax, lighting, blade glints, airborne particles and the final fade.
- Mix procedural cues with optional user-provided audio. Export shot-timed SRT captions.
- Resume completed shots from a local cache and check frame timing, audio alignment and portrait composition.

![Arka in eight poses from anticipation through the sword lift](Landscape/characters/performance.png)

## Install on a new computer

Use 64-bit Python 3.12, FFmpeg with libx264 and AAC support, and ffprobe. Keep both executables on PATH. On Ubuntu install the system libraries with this command.

```sh
sudo apt-get update
sudo apt-get install -y ffmpeg libgl1 libegl1 libfontconfig1 libglx0 libx11-6 python3-venv
```

Clone the V3 branch and enter the folder containing this README. Use a Python environment that Codex can access.

```sh
git clone --branch studio-v3 --single-branch https://github.com/santhoshkumar99999/chatgpt_skills.git
cd chatgpt_skills
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` on Linux. If your system names Python 3.12 `python3`, use that executable to create the environment.

```sh
python -m pip install -r epic-mythology-animation/requirements.txt
ffmpeg -version
ffprobe -version
python install.py
python epic-mythology-animation/scripts/verify_v3.py
```

The installer copies the skill into `$CODEX_HOME/skills`, defaulting to `~/.codex/skills`. It refuses to overwrite an existing copy. For a test installation use `python install.py --skills-dir out/test-skills`. To upgrade, first back up the installed skill outside your skills directory and move the existing folder there before installing. Keep the virtual environment and tell Codex which interpreter to use when needed.

## Activate in Codex

Start a new conversation. Restart Codex if the skill list needs refreshing. Invoke `$epic-mythology-animation` and provide a premise, language, duration and aspect ratio.

> Use $epic-mythology-animation to tell an original story of Arka protecting a river at dawn. Kannada subtitles, 20 seconds, 9:16. Reuse the keeper ID.

> Use $epic-mythology-animation to animate a courier returning a royal seal. Hindi, 30 seconds, 16:9. Build a new character design and use only sound effects.

> Use $epic-mythology-animation to render The Sky Messenger in portrait. Keep the original handoff timing and give me the storyboard and MP4.

## Render the V2 projects locally

The following commands use the repository's bundled skill. A fresh output folder leaves the approved timelines and downloaded masters untouched.

```sh
python epic-mythology-animation/scripts/rerender.py out/demo --preview
python epic-mythology-animation/scripts/rerender.py out/demo
```

Open `out/demo/film_v2.mp4` and `out/demo/vertical_test.mp4`. To render edits to the bundled Landscape and Lamp folders, replace `out/demo` with `.`. That replaces the two local masters. Keep the originals backed up.

For a different story, create a new project once. Edit its story.json, then rerun the last two commands as needed.

```sh
python epic-mythology-animation/scripts/create_project.py out/river --story epic-mythology-animation/examples/kannada_short.json
python epic-mythology-animation/scripts/storyboard.py out/river
python epic-mythology-animation/scripts/render.py out/river
```

## GitHub Actions

For V3, [Render Sky Messenger and test V3](https://github.com/santhoshkumar99999/chatgpt_skills/actions/workflows/studio-v3.yml) runs on pushes to `studio-v3` and supports manual dispatch from the default branch. It installs the skill on a standard Ubuntu runner, checks V2 and V3, and decodes both full-resolution masters. Download the `sky-messenger` artifact from the completed run within one day. It includes both films, boards and quality reports.

Open [Validate and render V2](https://github.com/santhoshkumar99999/chatgpt_skills/actions/workflows/validate.yml), select **Run workflow**, choose **studio-v2-stable**, and run. The standard Ubuntu job installs into a clean skills directory, tests the renderer, renders both example projects at full resolution, and verifies the decoded files. Select **Upload the two original example films for one day** only if you want a downloadable example artifact. Pushes to the stable branch validate automatically. No personal credentials are required in the workflow. Use only publishable content on this public repository.

## Project map

| Path | Contents |
| --- | --- |
| `epic-mythology-animation/SKILL.md` | Codex triggers and production workflow |
| `epic-mythology-animation/scripts/` | Drawing, rigs, cameras, lighting, sound, rendering and checks |
| `epic-mythology-animation/assets/` | Character templates, rig definitions, environments, effects and CI template |
| `epic-mythology-animation/presets/` | Performance, camera, colour and output settings |
| `epic-mythology-animation/examples/` | Standalone editable shot lists |
| `Landscape/`, `Lamp/` | Approved projects, identity locks, motion data and artwork |
| `review/` | Comparison images, per-frame measurements and portrait checks |
| `.github/workflows/` | GitHub Actions validation and optional example export |

## Limits and versioning

The renderer stages flat art in depth. Alternate view sheets are schematic. A new figure, a major viewpoint change or a painted scene needs original artwork. Codex prepares the creative material. The Python entry points expect structured JSON. Speech and musical scores require separate supported tools or supplied recordings. The technical checks cannot judge acting, cultural accuracy or every anatomical detail.

Keep the v2.0.0 tag fixed. Start future experiments on separate branches from a known commit. The earlier V1 work remains in its original project. This repository starts with the independently packaged V2 release.
