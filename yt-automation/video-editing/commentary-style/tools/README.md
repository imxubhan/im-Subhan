# Commentary tools

These helpers support the Commentary rules. They do not add background music, stock or synthetic sound effects, narration captions, speaker name tags, or text-box spam.

## What you need

- Python 3
- FFmpeg and FFprobe

Check with:

```bash
python3 --version
ffmpeg -version
ffprobe -version
```

## Clip prep: crop, blur leftover logos, mirror

Crop must stay between 12% and 20%. Every person's head and face must stay in frame, including secondary people. After crop, inspect the rendered frames. Blur any leftover logo, watermark, or broadcast UI. Mirror when the rules require it.

```bash
python3 commentary-style/tools/ffmpeg_clip_prep.py input.mp4 output.mp4 --crop-percent 15
python3 commentary-style/tools/ffmpeg_clip_prep.py input.mp4 output.mp4 --crop-percent 16 --blur-box 20,20,180,80 --mirror
```

`--blur-box` is `x,y,width,height` in pixels after the crop. Use more than one `--blur-box` if more than one leftover logo remains.

## Narration loudness

Normalize narration to -16 LUFS:

```bash
python3 commentary-style/tools/normalize_narration.py narration.wav narration-16lufs.wav
```

## Edit-plan check

Write an edit plan JSON, then check it against the shared rules:

```bash
python3 commentary-style/tools/verify_edit_plan.py path/to/edit-plan.json
```

A passing plan must:

- lock a fact-locked beat sheet, draft a Creative Editing Outline with primary and backup targets, wait for approval, and audit sourced frames before editing
- use no background music and no stock or synthetic sound effects
- keep the real clip's ambient audio unmuted
- take ambient bursts only from the real audio of the footage on screen
- use no cartoon or icon graphics in place of real footage
- use no generic venue padding and no crude flat-box framing
- follow the 70/20/10 graphic-frequency split
- default most 16:9 clips and stills to full-screen, give still images a Ken Burns zoom, and fill non-16:9 assets with clean blurred sides
- use no narration captions, speaker name tags, or text-box / badge spam
- copy every on-screen number verbatim from the script or a verified source
- keep standard clips at 6 seconds or less
- allow a speaking clip up to 12 seconds only with a screen break
- keep a 4 to 5 second break between clips from the same source
- crop each clip 12% to 20%, keep every face intact, and clear broadcast UI
- mirror a reused source video or give it a distinct visual treatment
- keep most shots free of floating overlays, and avoid robotic alternating layouts
- put 70% of effort on the first 30 seconds and not save a strong clip for the end
- extract and inspect frames from every cut, and not deliver the first unchecked render
- draft a Creative Editing Outline with 70/20/10 detail, a primary target and backup for every planned visual, and user approval unless review was explicitly skipped

See `example-edit-plan.json` for the expected shape.

Run the verifier tests with:

```bash
python3 commentary-style/tools/test_verify_edit_plan.py
```
