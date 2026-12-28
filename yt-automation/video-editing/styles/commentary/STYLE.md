# Commentary style

This is the Commentary editing style. It is built for faceless sports news and commentary: tennis, basketball, football, and racing. The same rules also work for other commentary videos that are driven by a voiceover.

Read this file first. Then read `config.json` for the exact numbers. Then open the skills listed below when you need the full method.

## What this style is

A Commentary video is a narrator telling a story over stills, simple graphics, captions, music, and short sound effects. There is no on-camera host. The voice is the clock. The picture follows the voice.

The viewer should always know:

1. What just happened
2. Who it happened to
3. Why the number or result matters

## Skills this style uses

Open these skill files in `yt-automation/video-editing/skills/`:

1. `opening-hook` — first 3 seconds
2. `sync-visuals-to-voiceover` — picture follows speech
3. `pacing-and-cuts` — shot length and cut points
4. `zooms-and-pans` — still images stay alive
5. `on-screen-text-and-captions` — readable words
6. `name-tags-and-stat-graphics` — names and numbers
7. `transitions` — mostly hard cuts
8. `music-sfx-and-ducking` — voice stays clear
9. `export-settings` — final file settings

## Story shape

A normal commentary video, short or long, follows this shape:

1. **Hook, 0.0 to 3.0 seconds.** Stakes, surprise, or a number. Large title. Voice starts by 0.40 seconds.
2. **Story beats.** One beat per topic, match, or sport. Each beat has a wide still, a name or label, and a stat if a number is spoken.
3. **Turn.** The moment the result flips. Cut closer. Show the number.
4. **Recap, last 3 to 5 seconds.** Restate the result in one line. Hold the last picture. Fade music.

A 30-second sample can cover four short sports beats. A longer video uses the same beat shape and repeats it.

## Picture rules

- Use stills, simple generated graphics, maps, scoreboards, or licensed footage. Do not use copyrighted match footage unless you have the rights.
- Every still longer than 1.5 seconds gets a slow zoom or pan.
- Default zoom: 100% to 108–112%.
- Default shot length: 2.0 to 4.5 seconds.
- Sport changes are hard cuts on the first word of the new sport.
- Keep captions, name tags, and stat cards locked to the screen. They do not zoom with the still.

## Graphic rules

- Captions: bold white, bottom center, max 2 lines.
- Name tag: lower left, appears on the spoken name, stays 2.4 to 4.0 seconds.
- Stat card: upper right, appears on the spoken number, stays 2.0 to 3.2 seconds.
- Sport label: small, top left, when the sport changes.
- One name tag and one stat card at a time.

Sport accent colors:

- Tennis: `#3CB371`
- Basketball: `#E87722`
- Football: `#4C9A2A`
- Racing: `#D7263D`
- General: `#F5C542`

## Sound rules

- Voice is the loudest track.
- Music is a quiet bed with no lyrics.
- Duck music by 8 to 10 dB while the voice speaks.
- Whooshes only on bigger changes, about -16 dB.
- Hits only on the hook, a key stat, or the recap.

## Sports commentary notes

Use generic names in plans and samples, such as Alex Rivera. Do not put real channel names, links, or private IDs in style files.

Beat ideas by sport:

- **Tennis:** set score, break point, match point, ranking.
- **Basketball:** quarter, time left, deficit, scoring run.
- **Football:** quarter, field position, turnover, score.
- **Racing:** lap, place, gap, last-lap change.

When the script changes sport, change all of these together:

1. The shot
2. The sport label
3. The accent color
4. The name tag, if a new person or team is named

## How an AI editor should apply this style

1. Read this style guide and `config.json`.
2. Read the voiceover script and mark line start and end times.
3. Build an edit plan with shots, captions, name tags, stats, transitions, music, and sound effects.
4. Follow the skill files for the exact method.
5. Export with the master settings in `config.json`, unless you are making a small repo sample.

A worked example lives in `yt-automation/video-editing/samples/commentary-30s/`.

## How to reuse this style for non-sports commentary

Keep the same hook, sync, pacing, captions, music, and export rules. Replace sport labels and stat cards with the topic's names and numbers. Example: a company name tag and a revenue stat card. The timing rules stay the same.
