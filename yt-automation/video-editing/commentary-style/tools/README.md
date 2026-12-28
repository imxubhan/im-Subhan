# Commentary tools

These helpers support the Commentary rules. They do not add background music, stock sound effects, narration captions, or speaker name tags.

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

Crop must stay between 12% and 20%. Faces must stay in frame. Blur any leftover logo or watermark. Mirror when the rules require it.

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

- use no background music and no stock sound effects
- use no narration captions and no speaker name tags
- keep standard clips at 6 seconds or less
- allow a speaking clip up to 12 seconds only with a screen break
- keep a 4 to 5 second break between clips from the same source
- crop each clip 12% to 20%
- put 70% of effort on the first 30 seconds and not save a strong clip for the end

See `example-edit-plan.json` for the expected shape.
