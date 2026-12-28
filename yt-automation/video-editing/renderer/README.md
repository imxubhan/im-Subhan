# Sample renderer

This small renderer turns the Commentary sample edit plan into an MP4.

It does not need photos, match footage, music files, or a recorded voice. It draws placeholder pictures and generates placeholder audio on the computer.

## What you need

- Python 3
- FFmpeg and FFprobe
- The Python packages in `requirements.txt`

On many computers FFmpeg is already installed. You can check with:

```bash
ffmpeg -version
ffprobe -version
python3 --version
```

Optional, but better for the sample voice:

- `espeak-ng`

If `espeak-ng` is missing, the renderer still works. It uses a simple generated tone voice instead of spoken words.

## Install

From `yt-automation/video-editing`:

```bash
python3 -m pip install -r renderer/requirements.txt
```

On Ubuntu or Debian, FFmpeg and the optional voice tool can be installed with:

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg espeak-ng
```

## Render the sample

From `yt-automation/video-editing`:

```bash
python3 renderer/render_sample.py samples/commentary-30s/edit-plan.json
```

The renderer writes:

- `samples/commentary-30s/commentary-30s.mp4`

It also prints the duration and file size. The sample should stay under about 5 MB.

## What the renderer does

1. Reads the edit plan.
2. Draws a placeholder still for each shot.
3. Adds a slow zoom or pan.
4. Draws captions, name tags, stat cards, sport labels, and the hook title.
5. Generates a placeholder voice, a quiet music bed, and short sound effects.
6. Ducks the music under the voice.
7. Exports an MP4 with FFmpeg.

Temporary files go in `renderer/work/`. That folder is ignored by Git.

## If something fails

- `ffmpeg: not found` means FFmpeg is not installed or not on PATH.
- `No module named PIL` means the Python packages are not installed.
- If the voice sounds like tones, install `espeak-ng` and render again.
