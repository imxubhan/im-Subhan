# Commentary style

This folder is the Commentary Channel Video Editing Skill and Library. It is the production guide for faceless YouTube commentary videos.

Tennis is the first sport. The shared rules in this folder apply to every Commentary niche. Sport folders hold only the extra formatting for that sport.

## Folder map

| Path | What it is |
| --- | --- |
| `SKILL.md` | Master AI editor workflow, from script to export |
| `RULES.md` | Every agreed general Commentary rule |
| `config.json` | Shared machine-readable parameters and guardrails |
| `resources/DRIVE_SAMPLES.md` | Human catalog of the 8 shared reference videos |
| `resources/samples.json` | Machine-readable Drive folder and file manifest |
| `tools/` | Python and FFmpeg helpers for clip prep, loudness, and checks |
| `tennis/` | Tennis visual style, palettes, boards, and sourcing playbook |

## Quick start for an AI editor

1. Read `SKILL.md` and follow the study and work playbook, then its 8 steps in order.
2. Read `RULES.md` and `config.json` before planning any cut.
3. If the video is Tennis, also read `tennis/STYLE.md`, `tennis/config.json`, and `tennis/RESOURCES.md`.
4. Study the 8 reference videos in `resources/samples.json`. Treat them as quality benchmarks, not a closed template list.
5. Read the full script, then transcribe the voiceover with word-level timing from `faster-whisper`. Lock literal visual cues and exact numbers into a beat sheet.
6. Draft a Creative Editing Outline with a primary target and backup for every planned real clip or specific visual. Present it and wait for approval before downloading heavy assets, assembling, or rendering, unless the user explicitly skips outline review.
7. Plan real clips first. Real clips are the number-one engagement driver. Audit sourced frames before editing.
8. Assemble clean-first. Run `tools/verify_edit_plan.py` before export.
9. Extract frames from every cut, inspect the render, fix failures, then finish with the QA checklist in `SKILL.md`.

## Quick start for a person

1. Open `RULES.md` to see the agreed editing rules in plain language.
2. Open `resources/DRIVE_SAMPLES.md` to watch the shared reference videos.
3. Open `tennis/STYLE.md` for Tennis colors, fonts, and clip sourcing.
4. Open `tools/README.md` if you want to crop a clip, blur a leftover logo, normalize narration, or check an edit plan.

## Drive home for these assets

The shared reference videos and Tennis niche assets live in Google Drive under `YT Projects`.

- YT Projects: `1Fe1jyomSBiXBIqwOynl9Zt5pYEAlfy-l`
- yt-automation: [folder](https://drive.google.com/drive/folders/1EvMFKvjB9Ur4r8pCIhA39YYndEvJG-k_) (`1EvMFKvjB9Ur4r8pCIhA39YYndEvJG-k_`)
- video-editing: [folder](https://drive.google.com/drive/folders/1Dk9os33mZkxdzLKlvl0hKFbdyxDqRicz) (`1Dk9os33mZkxdzLKlvl0hKFbdyxDqRicz`)
- styles/commentary: [folder](https://drive.google.com/drive/folders/1eHxZ_MY9qZdLFJg_EuMTZncFLkaZPsdg) (`1eHxZ_MY9qZdLFJg_EuMTZncFLkaZPsdg`)
- styles/commentary/samples: [folder](https://drive.google.com/drive/folders/1c8dgBECZ-9qtY8tPRFRlg4zW3hwL-mK8) (`1c8dgBECZ-9qtY8tPRFRlg4zW3hwL-mK8`)

Full sample links are in `resources/DRIVE_SAMPLES.md`. Tennis links are in `tennis/RESOURCES.md`.

## How to add a new sport folder

1. Create a folder next to `tennis/`. Use a short lowercase name: `nfl/`, `wnba/`, `f1/`.
2. Add `STYLE.md` for that sport's visual style, typography, palettes, framing, and clip-sourcing playbook.
3. Add `config.json` with that sport's machine-readable settings and Drive links.
4. Add `RESOURCES.md` with every Drive folder, file, ID, and breakdown for that sport.
5. Do not copy the shared Commentary rules into the sport folder. Point back to `../RULES.md` and `../config.json`.
6. Update this README, the top-level `../README.md`, and `SKILL.md` so the new sport is listed.

## Shared rules that never change by sport

- 70% of editing effort goes to the first 30 seconds, 20% to the first 2 minutes, and 10% to the rest. Motion graphics, emphasis text, and explainer graphics follow the same 70/20/10 frequency split.
- Real clips are the number-one driver.
- Study the samples, lock a fact-locked beat sheet, draft a Creative Editing Outline with primary and backup targets, wait for approval, then inspect sourced frames before cutting.
- No background music. No stock or synthetic sound effects. Keep real clip ambient audio. No narration captions. No speaker name tags. No text-box spam.
- Motion graphics are only for stats, rankings, timelines, comparisons, and tactical explainers. Do not replace real footage with cartoon icons, generic venue padding, or crude flat-box frames.
- Most clips and stills are clean full-screen 16:9. Still images use a smooth Ken Burns zoom. Non-16:9 assets use clean blurred-side fill with a sharp unstretched center.
- Standard clips stay at 6 seconds or less. A speaking clip may reach 12 seconds only by breaking the screen.
- Crop 12% to 20%, keep every person's face intact, clear all broadcast UI, and mirror reused clips or give them a distinct treatment.
- Visuals match the spoken phrase at the same moment. On-screen numbers stay verbatim from the script.
- Extract frames from every cut and fix self-QA failures before delivery.
