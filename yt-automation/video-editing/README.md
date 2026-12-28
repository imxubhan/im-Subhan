# Video editing library

This folder holds editing skills for an AI video editor. The editor is a coding agent that edits video with code. It reads these files and follows them.

The first finished style is **Commentary**. It lives in `commentary-style/`. Tennis is the first sport under that style. Later sports such as NFL, WNBA, and F1 can sit beside `tennis/` as their own folders.

## Folder layout

```
yt-automation/video-editing/
  README.md                         This index
  commentary-style/
    SKILL.md                        Master AI editor workflow
    README.md                       Overview, folder map, and quick start
    RULES.md                        Complete agreed Commentary rules
    config.json                     Shared machine-readable parameters
    resources/
      DRIVE_SAMPLES.md              Catalog of the 8 shared reference videos
      samples.json                  Machine-readable Drive manifest
    tools/                          Clip prep, loudness, and edit-plan checks
    tennis/
      STYLE.md                      Tennis visual style and sourcing playbook
      config.json                   Tennis palettes, fonts, boards, and Drive links
      RESOURCES.md                  Tennis recreations and style boards
```

## How an AI editor should start

1. Read this file and open `commentary-style/SKILL.md`.
2. Follow the study and work playbook, then the master skill from script and voiceover through export.
3. Load `commentary-style/RULES.md` and `commentary-style/config.json`.
4. Load the matching sport folder. For Tennis, that is `commentary-style/tennis/`.
5. Study `commentary-style/resources/` samples for restraint and pacing, not as a closed template list.
6. Use `commentary-style/tools/` for clip prep, narration loudness, and plan checks.
7. Extract frames from every cut and finish the mandatory self-QA in `commentary-style/SKILL.md` before delivery.

## How to add a future style

1. Create a new folder next to `commentary-style/`, for example `listicle-style/`.
2. Give it a master `SKILL.md`, a human `README.md`, a `RULES.md`, and a `config.json`.
3. Add sport or niche folders only when that style needs them.
4. Update this README so the new style is listed here.

## How to add a future sport under Commentary

1. Create a folder next to `tennis/`, for example `nfl/`, `wnba/`, or `f1/`.
2. Add `STYLE.md`, `config.json`, and `RESOURCES.md` for that sport.
3. Keep shared Commentary rules in `commentary-style/RULES.md`. Put only sport-specific formatting in the sport folder.
4. Update `commentary-style/README.md` and this file.

Keep new files inside `yt-automation/video-editing/`. Prefer exact numbers over vague advice.
