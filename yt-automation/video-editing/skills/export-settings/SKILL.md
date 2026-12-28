---
name: export-settings
description: Export commentary videos with exact YouTube-ready picture, sound, and file settings.
---

# Final export settings

Use this skill when the edit is finished and you need a file that can be uploaded or reviewed.

## Master export for YouTube

Use these settings for a real commentary video:

| Setting | Value |
| --- | --- |
| Container | MP4 |
| Video codec | H.264, High profile |
| Resolution | **1920×1080** |
| Frame rate | **30 fps** (24 fps is allowed if the whole project is 24 fps) |
| Pixel format | `yuv420p` |
| Scan | Progressive |
| Video quality | CRF **18 to 20** |
| Preset | `medium` or `slow` |
| Audio codec | AAC |
| Audio sample rate | **48000 Hz** |
| Audio channels | Stereo |
| Audio bitrate | **192 kbps** |
| Peak audio | **-1.0 dB** or lower |
| Fast start | `+faststart` so the file can start playing before it fully downloads |

Example FFmpeg flags:

```bash
ffmpeg -i input.mov -c:v libx264 -profile:v high -pix_fmt yuv420p -r 30 -crf 19 -preset medium -c:a aac -ar 48000 -ac 2 -b:a 192k -movflags +faststart output.mp4
```

## Sample and preview export

Use smaller settings when the file only needs to show the style in the repo:

| Setting | Value |
| --- | --- |
| Resolution | **1280×720** |
| Frame rate | **24 fps** |
| CRF | **28** |
| Audio bitrate | **96 kbps** |
| Target size | under **5 MB** for a 30-second sample |

A sample can be smaller than the master. The style guide still describes the master settings.

## Picture checks before export

1. Resolution matches the project. Do not stretch 1280×720 into 1920×1080 unless you planned that.
2. No black frames at the start.
3. No frozen last frame longer than **1.40 seconds** after the voice ends.
4. Captions and graphics stay inside the safe area.
5. The last shot holds, then the video ends. Do not cut off the final word.

## Sound checks before export

1. Voice is clear on a laptop speaker and on phone speakers.
2. Music stays under the voice.
3. No clip, no crackle, no sudden jump in volume.
4. The file is stereo, 48 kHz, AAC.
5. The first word is not cut off.

## File name

Use a plain name:

- Master: `commentary-episode-title.mp4`
- Sample: `commentary-30s.mp4`

Do not put private channel names, account IDs, or personal details in the file name.

## After export

1. Play the first 5 seconds.
2. Play one sport change.
3. Play the last 5 seconds.
4. Check the file size and duration with `ffprobe`.
5. If the sample is over 5 MB, raise CRF by 2 and export again.

## Checklist

- [ ] MP4, H.264, yuv420p, AAC, 48 kHz, stereo.
- [ ] Master is 1920×1080. Sample may be 1280×720.
- [ ] Audio peaks at -1.0 dB or lower.
- [ ] `+faststart` is on.
- [ ] The exported file was watched at the start, a middle cut, and the end.
