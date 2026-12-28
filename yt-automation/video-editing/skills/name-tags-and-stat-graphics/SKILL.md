---
name: name-tags-and-stat-graphics
description: Add lower-third name tags and simple stat cards with exact sizes, positions, and timing for commentary videos.
---

# Name tags and stat graphics

Use this skill when the voice names a person, team, or driver, or when the voice says a number that the viewer should remember.

These graphics are small, fast, and factual. They support the voice. They do not replace it.

Numbers below are for **1920×1080**. For **1280×720**, multiply sizes and positions by **0.67**.

## Name tag

A name tag is a lower-third label.

| Item | 1920×1080 | 1280×720 |
| --- | --- | --- |
| Position | Lower left | Lower left |
| Left margin | **72 px** | **48 px** |
| Bottom of tag | **168 px** above the bottom edge | **112 px** |
| Tag height | **92 px** | **62 px** |
| Tag min width | **420 px** | **280 px** |
| Name size | **36 px** bold | **24 px** |
| Role or sport size | **22 px** | **15 px** |
| Background | `#0B1220` at **88%** opacity | same |
| Accent bar | **8 px** wide, sport color | **5 px** |
| Name color | `#FFFFFF` | `#FFFFFF` |
| Role color | `#F5C542` | `#F5C542` |

Example:

```
ALEX RIVERA
TENNIS
```

### Name tag timing

1. Appear when the person or team is first named.
2. Fade or slide in over **8 frames** (about **0.27 seconds** at 30 fps, **0.33 seconds** at 24 fps).
3. Stay on screen for **2.4 to 4.0 seconds**.
4. Leave before the next person is named.
5. Do not keep a name tag on screen after the voice has moved to a new sport.

Only one name tag at a time.

## Stat card

A stat card is a small box that shows one number.

| Item | 1920×1080 | 1280×720 |
| --- | --- | --- |
| Position | Upper right | Upper right |
| Right margin | **72 px** | **48 px** |
| Top margin | **72 px** | **48 px** |
| Card width | **360 px** | **240 px** |
| Card height | **168 px** | **112 px** |
| Value size | **64 px** bold | **43 px** |
| Label size | **22 px** | **15 px** |
| Background | `#0B1220` at **90%** opacity | same |
| Value color | `#FFFFFF` | `#FFFFFF` |
| Label color | `#F5C542` | `#F5C542` |

Example:

```
2
MATCH POINTS SAVED
```

### Stat card timing

1. Appear on the spoken number, not before it.
2. Pop in over **6 frames**.
3. Stay on screen for **2.0 to 3.2 seconds**.
4. Show only one main number per card.
5. If two numbers are spoken close together, show the more important one. Wait at least **0.40 seconds** after the first card leaves before showing the second.

## Sport accent colors

Use one accent color per sport so the viewer can feel the change:

| Sport | Accent |
| --- | --- |
| Tennis | `#3CB371` |
| Basketball | `#E87722` |
| Football | `#4C9A2A` |
| Racing | `#D7263D` |
| General commentary | `#F5C542` |

## Layout rules

1. Name tags sit above the caption bar. Leave at least **16 px** between the tag and the captions.
2. Stat cards sit in the upper right. Do not cover the hook title.
3. Do not place a name tag and a caption on top of each other.
4. Keep both graphics inside the title-safe area.
5. Do not animate graphics with a bounce. Use a short fade or a short slide of **24 px**.

## What to write

- Name: first and last name, or team name. Keep it under **22 characters**.
- Role line: sport, position, or team. Keep it under **18 characters**.
- Stat value: the number only, such as `2`, `16-2`, `P3`, or `INT`.
- Stat label: 2 to 4 words, such as `MATCH POINTS SAVED`.

Use generic example names in samples, such as Alex Rivera. Do not put real channel names in templates.

## Sports commentary notes

- Tennis: match points, break points, sets, ranking.
- Basketball: score, run, quarter, time left.
- Football: quarter, down, turnover, score.
- Racing: lap, position, gap, pit stop.
- If the voice does not say the number, do not invent a stat card.

## Checklist

- [ ] Name tags appear on the spoken name.
- [ ] Stat cards appear on the spoken number.
- [ ] Only one name tag and one stat card are on screen at a time.
- [ ] Graphics stay clear of captions.
- [ ] Each graphic leaves within 4.0 seconds.
