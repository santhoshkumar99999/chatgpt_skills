# V2 release checks

## Original production evidence

The landscape master is 1920 × 1080 at 24 fps with 360 frames. The new portrait sequence is 1080 × 1920 at 24 fps with 72 frames. Both use H.264, BT.709 and mono AAC at 48 kHz. The release keeps the approved encodes unchanged. Re-encoding on another machine can produce different bytes.

- [Landscape metadata](film_v2.qc.json) and [portrait metadata](vertical_test.qc.json) report no duplicate candidates. The landscape cuts occur at frames 96, 192 and 288.
- [Audio and timing checks](sync.json) compare the AAC tracks against the clean mix with zero-lag correlation above 0.9999. Frame timestamp errors were below one microsecond.
- [All 360 paired measurements](review/frame_pairs.csv) and [eight visual comparisons](review/before_after.jpg) track the changes between versions. The comparison video contains the two original studio demonstrations and V2 sound.
- [Portrait measurements](review/portrait_stats.json) check the former edge seam across all 72 frames. The largest sky boundary difference was 0.30 on the 255-point scale.
- [Pose checks](Landscape/motion.json) include the head lift, pupil reveal, planted feet and continuity at the final cut. The shot-specific checker is for the examples only.

## Recheck the release

The [workflow history](https://github.com/santhoshkumar99999/chatgpt_skills/actions/workflows/validate.yml) shows the result for each pushed revision. Both examples render from a freshly installed skill. The tests also exercise a different square scene, subtitle export, cache reuse, rejection of identity drift and a small render covering the available sets, effects and camera keys.

Run the following from the project root in an isolated working copy. This replaces local outputs.

```sh
python epic-mythology-animation/scripts/smoke_test.py
python epic-mythology-animation/scripts/verify_v2.py
python epic-mythology-animation/scripts/rerender.py .
python prepare.py
python verify_sync.py
python inspect_portrait.py
```

Review the generated frames and audio as well. A technical pass cannot establish narrative quality or historical accuracy.
