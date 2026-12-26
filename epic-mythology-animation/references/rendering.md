# Local and hosted rendering

Use Python 3.12, requirements.txt, FFmpeg and ffprobe. CPU rasterization is the default. Optional --gpu probes installed video encoders and falls back to CPU. Rerun a project to reuse cached shots. V2 previews are 384 by 216 or 216 by 384. Supply original art at the intended output resolution.

From the skill directory run python scripts/rerender.py OUTPUT --preview or omit --preview for full-resolution examples. Use python scripts/verify_v2.py and python scripts/smoke_test.py for isolated tests. A custom film uses create_project.py and render.py as described in SKILL.md.

The repository workflow is .github/workflows/validate.yml. A copy is provided at assets/epic-render.yml. It requires the full repository including install.py and the Landscape and Lamp projects. The standard runner validates on pushes to studio-v2-stable and on manual dispatch. Manual export is optional and includes only the public procedural examples. Keep private stories, keys and reference footage out of the repository. For private work render locally or use a separately authorized private environment.
