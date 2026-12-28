# Video editing library

This folder is a starter library for an AI video editor. The editor is a coding agent that edits video with code. It can read these files later and follow them.

The first style in the library is **Commentary**. It is written for faceless sports news and commentary, especially tennis, basketball, football, and racing. The same core rules also work for other commentary videos that are driven by a voiceover.

The repo is public. These files use generic example names and results only. Do not add real channel names, links, IDs, or private details.

## Folder layout

```
yt-automation/video-editing/
  README.md                 This guide
  skills/                   Reusable editing techniques
    opening-hook/
    sync-visuals-to-voiceover/
    pacing-and-cuts/
    zooms-and-pans/
    on-screen-text-and-captions/
    name-tags-and-stat-graphics/
    transitions/
    music-sfx-and-ducking/
    export-settings/
  styles/
    commentary/
      STYLE.md              Readable Commentary style guide
      config.json           Exact Commentary settings
  samples/
    commentary-30s/         A 30-second worked example
      script.md
      timeline.md
      edit-plan.json
      commentary-30s.mp4
  renderer/                 Turns the sample plan into an MP4
    render_sample.py
    README.md
    requirements.txt
```

Each skill lives in its own folder and has a `SKILL.md` file. That file starts with a short name and description, then gives clear steps and numbers.

## How an AI editor should use this library

1. Open this README and note the style the video needs. For now, that style is Commentary.
2. Read `styles/commentary/STYLE.md` for the story shape and picture rules.
3. Read `styles/commentary/config.json` for the exact numbers: durations, zoom amounts, font sizes, positions, and audio levels.
4. Open the skill files listed in the style config when a step needs the full method.
5. Write an edit plan before rendering. The plan should list shots, captions, name tags, stats, transitions, music, and sound effects on a timeline.
6. Use `samples/commentary-30s/` as a model. Copy the shape, then replace the generic script with the new script.
7. Export with the master settings in the style config, unless the job is only a small preview.

The voiceover is the clock. Picture, captions, and graphics follow the spoken words.

## Skills in this starter library

| Skill | What it covers |
| --- | --- |
| `opening-hook` | The first 3 seconds |
| `sync-visuals-to-voiceover` | Lining picture and graphics up with speech |
| `pacing-and-cuts` | Shot length and where to cut |
| `zooms-and-pans` | Slow moves on still images |
| `on-screen-text-and-captions` | Captions and other readable text |
| `name-tags-and-stat-graphics` | Lower-third names and stat cards |
| `transitions` | Hard cuts and short blends |
| `music-sfx-and-ducking` | Music, sound effects, and keeping the voice clear |
| `export-settings` | Final MP4 settings |

## Sample video

`samples/commentary-30s/commentary-30s.mp4` is a short rendered example. It uses generated placeholder pictures and generated placeholder audio, so no outside or copyrighted media is required.

To render it again, follow `renderer/README.md`.

## How to add another style later

1. Create a new folder under `styles/`, for example `styles/listicle/`.
2. Add a readable `STYLE.md` and a machine-readable `config.json`.
3. Reuse existing skills when they still fit. Add a new skill folder only when the technique is truly new.
4. Add one short sample under `samples/` with a script, a timeline, an edit plan, and a small rendered video if possible.
5. Update this README so the new style is listed in the folder layout and in the "how to use" steps.

Keep new files inside `yt-automation/video-editing/`. Keep the writing plain and specific. Prefer exact numbers over vague advice.
