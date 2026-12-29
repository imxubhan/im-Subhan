---
name: commentary-video-editing
description: Edit faceless YouTube commentary videos (starting with Tennis, extensible to NFL, WNBA, F1, and other niches) using agreed retention pacing, real-clip sourcing, Content ID safety, zero-latency visual matching, and custom motion graphics.
---

# Commentary video editing

Use this skill to edit a faceless Commentary video. Tennis is the first sport folder. The same workflow applies when `nfl/`, `wnba/`, `f1/`, or another sport folder is added.

Read these files before cutting:

1. `RULES.md` — every agreed general rule
2. `config.json` — shared machine-readable guardrails
3. The matching sport folder, starting with `tennis/STYLE.md` and `tennis/config.json`
4. `resources/samples.json` and `resources/DRIVE_SAMPLES.md` — the 8 shared reference videos

The 8 Drive samples are examples and quality benchmarks. They are not a closed template list. Design fresh visuals to fit the script, at the same quality bar.

Work like a human editor. Study first, lock the facts, draft a Creative Editing Outline, wait for approval, inspect real frames, assemble clean, then inspect the render. Do not skip ahead to code shortcuts.

## Drive roots

- YT Projects ID: `1Fe1jyomSBiXBIqwOynl9Zt5pYEAlfy-l`
- yt-automation: [folder](https://drive.google.com/drive/folders/1EvMFKvjB9Ur4r8pCIhA39YYndEvJG-k_) (`1EvMFKvjB9Ur4r8pCIhA39YYndEvJG-k_`)
- video-editing: [folder](https://drive.google.com/drive/folders/1Dk9os33mZkxdzLKlvl0hKFbdyxDqRicz) (`1Dk9os33mZkxdzLKlvl0hKFbdyxDqRicz`)
- styles/commentary: [folder](https://drive.google.com/drive/folders/1eHxZ_MY9qZdLFJg_EuMTZncFLkaZPsdg) (`1eHxZ_MY9qZdLFJg_EuMTZncFLkaZPsdg`)
- styles/commentary/samples: [folder](https://drive.google.com/drive/folders/1c8dgBECZ-9qtY8tPRFRlg4zW3hwL-mK8) (`1c8dgBECZ-9qtY8tPRFRlg4zW3hwL-mK8`)

## How to study and how to work

Follow this playbook before, during, and after the 8 editing steps. The steps below still apply. This section tells you how to operate.

### Pre-edit study protocol

Do this before downloading a pile of clips or cutting anything.

1. Study the Drive reference samples. If Drive is not connected, study the specs in `resources/samples.json` and `resources/DRIVE_SAMPLES.md`. Learn why they work: restraint, visual storytelling, pacing, and contrast. Do not copy a template onto every shot.
2. Read the entire script and title first. Then run word-level timestamp alignment on the voiceover with `faster-whisper` or Whisper.
3. Build a fact-locked beat sheet before sourcing. Lock:
   - every literal visual cue, such as "yellow wall", "shiny letters", or "Watch the clip closely"
   - every exact number, date, view count, ranking, score, and quote
   - the first 30 seconds, the first 2 minutes, and the rest
4. Hunt deeply across X, TikTok, Instagram, and Facebook for real or rare clips. Use YouTube only after that search. Do not pad with unrelated match B-roll. Search enough to name targets. Do not download heavy assets yet.
5. Draft a Creative Editing Outline. Map every real clip, matching B-roll, still image, graphic, and added-value beat. Give every planned real clip or specific visual a primary target and a backup alternative. See the outline and approval gate below.
6. Present the outline to the user. Wait for review, feedback, or approval before downloading heavy assets, assembling, or rendering, unless the user explicitly says to skip outline review and render directly.

### Execution discipline

Work in this order. Do not jump to a repeating layout loop.

1. **Beat sheet and fact lock.** Put 70% of craft on the first 30 seconds, 20% on the first 2 minutes, and 10% on the rest. Apply the same 70/20/10 split to motion graphics, emphasis text, and explainer graphics.
2. **Creative Editing Outline and approval.** Draft the outline at 70/20/10 detail, present it, and wait. Do not assemble or render before that gate, unless the user explicitly skips outline review.
3. **Source frame audit.** After approval, download the planned assets. Inspect the actual clips and photos before editing. Check resolution, every person's face, broadcast UI, aspect ratio, and whether the frame fits the spoken phrase.
4. **Clean-first assembly.** Default to clean full-screen 16:9 visuals. Give still images a smooth Ken Burns zoom. Fill non-16:9 assets with a clean blurred copy of the same clip or image. Add motion graphics or designed framing only when the beat earns it. Never use one treatment as a repeating loop.
5. **Mandatory visual and audio self-QA.** Inspect the rendered video before delivery. See the anti-shortcut section below.

## Step 1. Read the script, title, and voiceover

1. Read the title, the full script, and the finished voiceover file.
2. Transcribe the voiceover with `faster-whisper` at **word-level** timing. Phrase cuts must land on the exact spoken words.
3. Mark:
   - the hook in the first 30 seconds
   - the first 2 minutes
   - the main star, if 80% to 90% of the script is about one person
   - the video intention and tone: positive, or negative / questioning
   - every line that teases a deeper reason
   - every line that names a person, match, stat, or emotion
   - every literal visual cue the narrator names
   - every exact number, date, view count, ranking, score, and quote
4. Write those marks into a fact-locked beat sheet. Do not start picture editing from an untimed script or an unlocked fact list.
5. After the beat sheet, draft the Creative Editing Outline and wait for approval before downloading heavy assets, assembling, or rendering.

## Step 2. Load shared rules and the sport folder

1. Load `RULES.md` and `config.json`.
2. Load the sport folder that matches the video. For Tennis, load:
   - `tennis/STYLE.md`
   - `tennis/config.json`
   - `tennis/RESOURCES.md`
3. If a later sport folder exists, load that folder instead of Tennis.
4. If a rule in a sport folder conflicts with `RULES.md`, follow `RULES.md`.

## Step 3. Plan the retention curve and real-clip selection

Effort split:

- **70%** of editing effort on the first 30 seconds
- **20%** on the first 2 minutes
- **10%** on the rest of the video

Apply the same 70/20/10 split to motion graphics, emphasis text, and explainer graphics:

- **First 30 seconds (70% of graphic effort):** 1 to 2 high-impact moments — a clean explainer or motion graphic, or a punchy emphasis-text hit — mixed with clean real clips. Never a text box on every cut.
- **0:30 to 2:00 (20% of graphic effort):** 1 to 2 purposeful graphics across this 90-second stretch, only when a real stat, ranking, timeline, or comparison earns it.
- **2:00 to the end (10% of graphic effort):** at most 1 graphic every 60 to 90 seconds, or only for a major turning point. Clean real clips and B-roll carry the rest.

Do **not** save a strong clip for the end. Most viewers drop before the end.

Real clips are the number-one driver. Plan the strongest available real speaking clips first, then match footage, then custom graphics.

Opening clip rotation:

- Rotate opening clip types.
- Do not use one fixed template.
- Do not choose at random.
- Choose from the clips and data that exist, and from what fits the hook best.

Advance videos:

- Videos are often made 1 to 2 days before fresh event clips exist.
- Blend older clips seamlessly into the current angle so viewers do not notice.

Real-clip selection decision process:

1. Judge whether the title hook, such as a big name at the start, is pure CTR clickbait or real to the video's angle.
2. Match the video's intention and tone.
3. Search hard for the primary best-fit clip first.
4. Fall back to an alternative, such as the player speaking, only after a hard search comes up empty.

Intro placement:

- Insert a real clip right after a key narration line when someone says that exact sentence or idea.
- Insert 2 to 3 second real ambient audio bursts, such as crowd cheering or chants, right on matching narration words. Those bursts must come from the real recorded audio of the footage on screen.
- Protect the curiosity gap in the intro. Hint at the deeper reason. Do not reveal the payoff too early.
- If no clip matches a deeper tease, fall back to a familiar positive clip that represents the surface idea, used for contrast.

## Creative Editing Outline and approval gate

Draft this outline after the samples, the full script, the word-level timestamps, and the fact-locked beat sheet. Draft it **before** downloading heavy assets, editing, or rendering.

Keep the outline scannable. Map:

- where every **real clip** goes
- where **matching B-roll** and **still images** go, with a smooth center zoom-in or zoom-out on stills
- where **motion graphics, emphasis text, and explainer graphics** go, following the 70/20/10 graphic-frequency split
- where the editor will **add value over clips**: intentional framing, 2 to 3 second real ambient crowd bursts, visual contrast beats, and pacing shifts

Scale the outline detail to the 70/20/10 effort split so the user can review it quickly:

- **First 30 seconds (70%):** detailed beat-by-beat plan
- **0:30 to 2:00 (20%):** concise key beats
- **2:00 to the end (10%):** high-level section blocks

For every planned real clip or specific visual, name **both**:

- **Primary target:** prioritize new, hidden, unseen clips from small accounts across X, TikTok, Instagram, and Facebook. Prefer raw fan reactions, court-side or behind-the-scenes clips, and smaller creators over recycled mainstream YouTube highlights.
- **Backup alternative:** a concrete fallback if the primary is genuinely unavailable after a thorough search. Use an alternate real clip angle, a verified social photo with a smooth zoom, or clean matching B-roll. Never stall, invent a clip, or drop in unrelated match footage.

Present the Creative Editing Outline to the user. Wait for review, feedback, or approval before assembling and rendering. Skip this wait only if the user explicitly says to skip outline review and render directly.

Write the same outline into the edit plan JSON so `tools/verify_edit_plan.py` can check it.

## Step 4. Source real clips and raw social footage

Download heavy assets only after the Creative Editing Outline is approved, unless the user explicitly skipped outline review.

Search all of these, not YouTube alone:

- X
- TikTok
- Instagram
- Facebook
- YouTube, only as one source among others

Hunt deeply. Look for rare, hidden, unseen clips, especially raw real fan or audience emotions. Do not rely on standard YouTube highlights. Do not lazily pad with unrelated match B-roll.

Before a sourced clip or photo goes on the timeline, audit the actual frames: resolution, every person's face, leftover broadcast UI, and phrase fit.

Strictly avoid news channels.

Credible real-clip voices include ex-players, YouTubers, coaches, TV analysts, and podcast hosts.

If the video is Tennis, also follow the sourcing playbook in `tennis/STYLE.md`.

## Step 5. Apply Content ID safety

Duration:

- Standard maximum continuous clip duration: **6 seconds**.
- A real speaking clip may run up to **12 seconds** of continuous audio only by **breaking the screen**: place a related image or video clip in front of the running clip so the visual breaks while the audio keeps running.
- Never place two 6-second clips from the same source video back-to-back. That counts as 12 seconds for copyright.
- Leave a **minimum 4 to 5 second visual break** from another source between clips from the same source video.

Picture safety:

- Crop **12% minimum to 20% maximum** per clip to remove logos.
- Never crop off **any** person's head or face, including secondary people in the frame.
- After every crop, check the actual cropped or rendered frames, or face bounding boxes. Do not ship a partial or beheaded face.
- Logo and watermark removal applies to **all broadcast overlays and UI**: score bugs, serve-speed boxes, chyrons, clocks, corner watermarks, and leftover logos. Crop or blur every one of them.
- Mirror clips intentionally to avoid copyright claims.
- Whenever the same source video is reused in the same edit, mirror it horizontally or give that reuse a distinct visual treatment.

Use `tools/ffmpeg_clip_prep.py` for crop, leftover-logo blur, and mirroring. After prep, inspect the rendered frames before the clip goes on the timeline.

## Step 6. Apply visual value

Zero-latency sync:

- Visuals must match what the narrator says at the exact same moment.
- Cut tightly to each exact voiceover phrase from the word-level transcript.
- When narration names a visual detail, the visual on screen at that exact second must show that literal detail.
- When narration tells the viewer to watch a clip, show the actual video clip at that second. Do not show a still photo.
- Do not drop random on-court match B-roll when the narration is describing an off-court or viral moment.

Main-star visual share:

- If 80% to 90% of a script is about one main star, 70% to 90% of visuals must feature that star.
- Use exact match or event footage for specific moments.
- Use general B-roll or photos of that star during general commentary.
- Never pad the intro with generic dark stadium or venue shots when real clips or photos of the main star exist.

Text and graphics:

- No narration captions.
- No speaker name tags.
- No text-box or badge spam. Floating boxes, fact badges, and corner cards on most shots are disguised captions.
- Most shots should be clean visuals with no floating card or box.
- Reserve on-screen text and motion graphics for selective punchlines, key milestones, or real data moments. Do not repeat every narration phrase.
- Follow the 70/20/10 graphic-frequency split: 1 to 2 high-impact graphic or emphasis-text moments in the first 30 seconds; 1 to 2 purposeful graphics from 0:30 to 2:00 only when a real stat, ranking, timeline, or comparison earns them; at most 1 graphic every 60 to 90 seconds after 2:00, or only for a major turning point.
- Motion graphics are only for stats, rankings, timelines, comparisons, and tactical or technical explainers.
- Never generate a literal cartoon or icon graphic, such as drawing red and green balloons on a grid, for something that already exists in the real video or photos.
- Every number, date, view count, ranking, or quote on screen must come verbatim from the script or a verified source. Never invent, round up, or inflate a stat.
- Use niche-specific motion graphics, punchline emphasis text, lower-third text, and clip framing or backgrounds.
- Lower-third text is a short fact, stat, or punchline. It is not a name tag and not a running caption.

Creative freedom:

- Watch the 8 shared samples as quality benchmarks.
- Do not treat them as the only allowed layouts.
- Create original explainers, motion graphics, and framings at the same quality bar to fit the script.
- Default most video clips and still images to clean full-screen 16:9.
- Still images must use a smooth zoom-in toward center or zoom-out animation (subtle Ken Burns motion) so they never sit dead static. Keep every person's head and face safely inside the frame for the whole move.
- Whenever a video clip or image is not 16:9, such as a vertical 9:16 social clip or a 4:5 portrait photo, fill the left and right sides with a clean blurred copy of the same clip or image. Keep the center sharp and unstretched. Clean blurred-side fill is the standard treatment for non-16:9 assets.
- Never stretch or distort the subject to force a 16:9 frame.
- Never slap crude plain colored boxes, such as thin white or green frames on a flat purple or solid background.
- Do not fall into a robotic alternating template, such as a full-screen clip, then a yellow-bordered card plus text box, every 3 to 5 seconds.
- Use intentional broadcast-grade framing with depth and shadow as in the reference samples when a beat earns a designed frame. Vary clean full-screen shots, blurred-side fills for non-16:9 assets, intentional framing, and purposeful motion graphics.

Transitions and subscribe pop-ups are deprioritized. Keep cuts tight and clean.

Shared sample folders and files:

- explainer: [folder](https://drive.google.com/drive/folders/1RHMe62Q_0VinW2AosOAF5hzHPw6mk2PZ) (`1RHMe62Q_0VinW2AosOAF5hzHPw6mk2PZ`)
  - [explainer-sample-1.mp4](https://drive.google.com/file/d/1enHLwRLxVfFWFbLXSw3ufQGPPfx69PpR/view) (`1enHLwRLxVfFWFbLXSw3ufQGPPfx69PpR`)
  - [explainer-sample-2.mp4](https://drive.google.com/file/d/1b43FXnEzCYPAKiyY039dOcdy4Z2DOGL4/view) (`1b43FXnEzCYPAKiyY039dOcdy4Z2DOGL4`)
  - [explainer-sample-3.mp4](https://drive.google.com/file/d/1_-EKaf6acz8iTsKMktTG1hipkZdTWGx7/view) (`1_-EKaf6acz8iTsKMktTG1hipkZdTWGx7`)
- motion-graphics: [folder](https://drive.google.com/drive/folders/1-XZzoAfgnImeIkBc8IUlzWtTU0N8eXqs) (`1-XZzoAfgnImeIkBc8IUlzWtTU0N8eXqs`)
  - [motion-graphics-1.mp4](https://drive.google.com/file/d/1544KqJKeJ4WmmmL1Af7DzZU3-Giih5Ek/view) (`1544KqJKeJ4WmmmL1Af7DzZU3-Giih5Ek`)
  - [motion-graphics-2.mp4](https://drive.google.com/file/d/15mPJ50vB8v-PJwRcM56o2z0HofFw5Kvn/view) (`15mPJ50vB8v-PJwRcM56o2z0HofFw5Kvn`)
- framing-over-clips: [folder](https://drive.google.com/drive/folders/1vrX2-VGEePSorwZPZE82pQ8h_dIuQOvj) (`1vrX2-VGEePSorwZPZE82pQ8h_dIuQOvj`)
  - [framing-over-clips-1.mp4](https://drive.google.com/file/d/1ia7z5ZOTWxgWiuWH3upl314wBvYcNxS5/view) (`1ia7z5ZOTWxgWiuWH3upl314wBvYcNxS5`)
  - [framing-over-clips-2.mp4](https://drive.google.com/file/d/1rZOhA8TE5CVt2UlUVYuv5ry0OA58dmDz/view) (`1rZOhA8TE5CVt2UlUVYuv5ry0OA58dmDz`)
  - [framing-over-clips-3.mp4](https://drive.google.com/file/d/1yGRcHxujcdX2eoPyRYzrWGTsNzuDbgWe/view) (`1yGRcHxujcdX2eoPyRYzrWGTsNzuDbgWe`)

Tennis niche assets:

- wta-tennis: [folder](https://drive.google.com/drive/folders/1j-5d0HoTJgRCzLNSUXP7lQhSx0K2wa89) (`1j-5d0HoTJgRCzLNSUXP7lQhSx0K2wa89`)
- recreations: [folder](https://drive.google.com/drive/folders/1KQmcfxTy3m2vLg4Wie4iP099w9DiVuWa) (`1KQmcfxTy3m2vLg4Wie4iP099w9DiVuWa`)
  - [eala-explainer-sample-2-10s.mp4](https://drive.google.com/file/d/19sQkqnBi0UmEqKthZO9iaIJbWne8S14H/view) (`19sQkqnBi0UmEqKthZO9iaIJbWne8S14H`)
  - [eala-hitlist-sample-3.mp4](https://drive.google.com/file/d/1WXwCe1xSx-T06SSTj4pRjS10PBlN8DN0/view) (`1WXwCe1xSx-T06SSTj4pRjS10PBlN8DN0`)
- style-boards: [folder](https://drive.google.com/drive/folders/1MuO9PmFbcTh_RkAigXl-c86NtZkQHzCz) (`1MuO9PmFbcTh_RkAigXl-c86NtZkQHzCz`)
  - [style1-hardcourt-broadcast.png](https://drive.google.com/file/d/11sQ8fJ3keCvGglqLGqoqPzE96lhORgsb/view) (`11sQ8fJ3keCvGglqLGqoqPzE96lhORgsb`)
  - [style2-wta-dark-volt.png](https://drive.google.com/file/d/11KItrRul9-71GKe8ECnhocsnWifLg9-7/view) (`11KItrRul9-71GKe8ECnhocsnWifLg9-7`)
  - [style3-editorial-clay.png](https://drive.google.com/file/d/1cYOmvCW4MDJjFkGN83q7Z6Z6V3_-zq7b/view) (`1cYOmvCW4MDJjFkGN83q7Z6Z6V3_-zq7b`)

Full visual specs are in `resources/DRIVE_SAMPLES.md`. Tennis breakdowns are in `tennis/RESOURCES.md`.

## Step 7. Audio mix

- No background music, including upbeat beds under the narration.
- No stock or synthetic sound effects of any kind, including fake crowd cheers, whooshes, pops, risers, and hits.
- Never mute the real clip's ambient audio.
- Narration normalized to **-16 LUFS**. Use `tools/normalize_narration.py`.
- Real speaking clips sit with the narration. Do not bury a speaking clip under the narrator.
- Use only short 2 to 3 second bursts of real ambient sound from the footage on screen, placed on matching narration words. Ambient crowd or room sound may come only from that footage's recorded audio track.

## Anti-shortcut: where AI agents slide

These are the shortcuts that showed up in real tests. Do not take them.

- Looping a programmatic box or badge overlay on every cut because it is easy in code. That turns overlays into disguised captions.
- Putting a text box, motion graphic, or explainer on every cut, or ignoring the 70/20/10 graphic-frequency split.
- Stretching or distorting a non-16:9 clip or image to fill 16:9, instead of filling the sides with a clean blurred copy of the same asset.
- Leaving a still image dead static, with no smooth Ken Burns zoom-in toward center or zoom-out.
- Slapping crude plain colored boxes, such as thin white or green frames on a flat purple or solid background.
- Repeating a yellow-bordered card plus text-box template on every cut.
- Generating a literal cartoon or icon graphic for something that already exists in the real video or photos.
- Padding the intro with generic dark stadium or venue B-roll when real clips or photos of the main star exist.
- Blindly auto-cropping without inspecting frames, which chops off heads or faces of secondary people.
- Leaving broadcast score bugs, serve-speed boxes, or chyrons uncropped and unblurred.
- Dropping generic on-court match clips during off-court stories, or showing a still photo when the narrator says "watch the clip."
- Hallucinating or rounding stats on screen instead of copying them verbatim from the script.
- Sneaking in upbeat background music, transition whoosh or pop SFX, or synthetic crowd cheers instead of keeping the real clip audio.
- Muting the real clip's ambient audio.
- Delivering the first render without inspecting extracted frames of every cut.
- Downloading a pile of clips, assembling, or rendering before the Creative Editing Outline is approved.
- Locking the plan to one clip with no backup, then stalling, inventing footage, or dropping in unrelated match B-roll when that clip is missing.

If a step is easy to automate and hard to notice, inspect it by eye.

## Mandatory pre-delivery self-QA

Do not deliver the first render.

1. Extract frames or a contact sheet from **every cut** of the rendered video.
2. Visually inspect every single cut against this checklist:
   - every person's head and face is intact, including secondary people
   - zero leftover broadcast UI: score bugs, serve-speed boxes, chyrons, clocks, watermarks
   - zero caption-like box or badge spam
   - every on-screen number, date, view count, ranking, or quote matches the script verbatim
   - the visual at that second matches the spoken phrase, including named details and "watch the clip" lines
   - reused source videos are mirrored or given a distinct visual treatment
   - layouts vary; no robotic alternating template, crude flat-box frames, stretched subjects, or generic venue padding
   - most shots are clean full-screen 16:9; still images have a smooth Ken Burns zoom with faces still inside the frame; non-16:9 assets use clean blurred-side fill with a sharp unstretched center
   - motion graphics, emphasis text, and explainer graphics follow the 70/20/10 frequency split, and are used only for stats, rankings, timelines, comparisons, or tactical explainers, never as cartoon stand-ins for real footage
3. Listen to the mix. Confirm narration is at -16 LUFS, there is no background music, and the audio has zero synthetic or stock SFX, including whooshes and pops. Real clip ambient audio stays unmuted.
4. Fix every failure, re-render, and inspect again. Only then deliver.

## Step 8. QA checklist before final export

- [ ] Drive samples or `resources/samples.json` specs were studied before cutting.
- [ ] A fact-locked beat sheet exists, with literal visual cues and exact numbers locked before sourcing.
- [ ] A Creative Editing Outline was drafted before heavy downloads, editing, or rendering. First 30 seconds are beat-by-beat, 0:30 to 2:00 are key beats, and 2:00 to the end are section blocks.
- [ ] Every planned real clip or specific visual has a primary target and a concrete backup alternative.
- [ ] The user reviewed and approved the outline, or explicitly skipped outline review and asked to render directly.
- [ ] Sourced clips and photos were frame-audited for resolution, faces, broadcast UI, and phrase fit before editing.
- [ ] Word-level transcript exists, and every cut matches the spoken phrase.
- [ ] 70% of the strongest work is in the first 30 seconds. No strong clip was saved for the end.
- [ ] Graphic frequency follows 70/20/10: 1 to 2 high-impact moments in the first 30 seconds, 1 to 2 purposeful graphics from 0:30 to 2:00, and at most 1 graphic every 60 to 90 seconds after 2:00.
- [ ] Real clips were searched across X, TikTok, Instagram, and Facebook, not only YouTube highlights.
- [ ] No news-channel footage is used.
- [ ] Title hook was judged as clickbait or real to the angle, and tone matches the video.
- [ ] Intro protects the curiosity gap.
- [ ] No clip runs longer than 6 seconds unless it is a speaking clip with a screen break, and then no longer than 12 seconds of audio.
- [ ] No two clips from the same source sit back-to-back without a 4 to 5 second break from another source.
- [ ] Every clip is cropped 12% to 20%. Every person's head and face stay intact, including secondary people. Cropped or rendered frames were checked.
- [ ] Every broadcast overlay and UI element is cropped or blurred: score bugs, serve-speed boxes, chyrons, clocks, corner watermarks, and leftover logos.
- [ ] Reused source videos are mirrored or given a distinct visual treatment.
- [ ] Named visual details appear on screen at the spoken second. "Watch the clip" lines show the actual video, not a still.
- [ ] Off-court or viral narration is not covered with random on-court match B-roll.
- [ ] If one star owns 80% to 90% of the script, that star owns 70% to 90% of the visuals. The intro is not padded with generic venue B-roll when real star footage exists.
- [ ] No narration captions. No speaker name tags. No text-box or badge spam.
- [ ] Most shots are clean full-screen 16:9 visuals. On-screen text is reserved for selective punchlines, milestones, or real data.
- [ ] Still images use a smooth zoom-in toward center or zoom-out. Heads and faces stay inside the frame.
- [ ] Non-16:9 clips and images use clean blurred-side fill of the same asset. The center stays sharp and unstretched.
- [ ] Motion graphics are only for stats, rankings, timelines, comparisons, or tactical explainers. No cartoon or icon stand-in for real footage.
- [ ] Every on-screen number, date, view count, ranking, or quote is verbatim from the script or a verified source.
- [ ] Layouts vary. No robotic alternating template. No stretched or distorted subjects. No crude flat-box framing. No repeating yellow-bordered card plus text-box template.
- [ ] No background music. No stock or synthetic sound effects, including whooshes and pops.
- [ ] Narration is at -16 LUFS.
- [ ] Real clip ambient audio stays unmuted. Ambient bursts are real audio from the footage on screen and last 2 to 3 seconds.
- [ ] Graphics meet the Drive sample quality bar, including original designs made for this script.
- [ ] `tools/verify_edit_plan.py` passes on the edit plan.
- [ ] Frames or a contact sheet were extracted from every cut of the rendered video and visually inspected.
- [ ] Every self-QA failure was fixed before delivery. The first unchecked render was not shipped.
- [ ] Export is 1920x1080, 30 fps, H.264, yuv420p, AAC, 48 kHz, stereo, unless the job asks for another delivery size.

## Tools

See `tools/README.md`.

- `tools/ffmpeg_clip_prep.py` — crop 12% to 20%, blur leftover logos, mirror
- `tools/normalize_narration.py` — narration to -16 LUFS
- `tools/verify_edit_plan.py` — check an edit plan against these rules
