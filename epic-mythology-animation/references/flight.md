# Staging a release

Use examples/messenger.json as a working reference. Give a new film its own story file and output directory. The included eight-second scene has no dialogue. All sound effects are synthesized in audio_manager.py.

## Timing

- The global performances table stores named tracks. Use a number for a constant or ordered [fraction, value] keys across the entire film. A track in blocking.keeper continues through cuts. Shot blocking overrides individual fields. A track takes precedence over shot pose presets.
- Set hand to palm to hide the blade and enable finger movement. Animate spread between 0 and 1. Control the hand position with lift and shoulder, then use wrist for tilt. The built-in profile rig uses actor-local coordinates with the feet at y = 330.
- Use flight on a stationary, side-facing profile rig with a track and palm. Keep its blocking, facing and scale constant. The bird follows a point on the wrist up to the release time in seconds from film start. Its path rows contain seconds since release, horizontal offset, vertical offset, scale and tilt in degrees. Start with [0, 0, 0, 1, 0]. Up is negative y. The path holds its last key. Remove flight to leave the palm empty. The built-in prop is the golden bird. Other props require new art.
- The bird flaps three times per second after takeoff. Place flutter cues just before each downstroke. Use chirp for a short bird call. Cue times are seconds from shot start. Check timing again if you move the release.

## Cameras and set

Use moonriver as the environment. Change set.moon and set.portrait_moon to reposition the moon and its reflection. Coordinates refer to a 1600 by 900 stage.

Keep camera angle and movement as in the example. Path rows are [fraction of shot, center x, center y, zoom]. Supply path and portrait_path with increasing times from 0 to 1, positive zoom, and a separate composition for each ratio. Internal keys carry velocity through a move and ease at direction changes. Lens, shake and roll controls still apply.

## Production checks

Run scripts/studio.py PROJECT --story STORY.json --board-only once. Check storyboard.jpg, then run scripts/studio.py PROJECT --preview. Edit PROJECT/story.json for revisions. Use scripts/studio.py PROJECT to export final/film.mp4 and final/film.qc.json. Use separate projects for each aspect ratio. Project files, artwork and audio are local. Only publish original examples with authorization.

Run scripts/verify_v3.py for the bundled scene. For other stories adapt the checks to the cast, blocking and important landmarks. Always inspect the actual shots for overlaps, visual continuity and motion. The landmarks are an approximation of framing.
