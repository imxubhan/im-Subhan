---
name: on-screen-text-and-captions
description: Place readable captions and on-screen text with exact sizes, positions, and timing for commentary videos.
---

# On-screen text and captions

Use this skill for spoken captions, short labels, and any words that must be read while the voiceover plays.

Faceless videos need captions. Many people watch with sound off, and sports names are easy to miss.

## Caption style

These numbers are for a **1920×1080** video. For **1280×720**, multiply sizes by **0.67** and round to a whole number.

| Item | 1920×1080 | 1280×720 |
| --- | --- | --- |
| Caption font size | **52 px** | **35 px** |
| Caption font weight | Bold | Bold |
| Caption color | `#FFFFFF` | `#FFFFFF` |
| Caption outline | **4 px** black, or a dark bar | **3 px** |
| Caption bar | `#000000` at **70%** opacity | same |
| Max caption width | **1600 px** | **1060 px** |
| Bottom margin | **72 px** | **48 px** |
| Side margin | **80 px** | **54 px** |
| Max lines | **2** | **2** |
| Max characters per line | **42** | **42** |

Use a clean sans-serif font. Inter, Liberation Sans, or DejaVu Sans are fine.

## Caption timing

1. Show the caption on the first spoken word of the line.
2. Hide the caption on the last spoken word, or up to **0.08 seconds** later.
3. Do not leave a caption on screen during the gap before the next line.
4. If a line is longer than 42 characters, split it into two lines. Split at a natural pause, not in the middle of a name.
5. Never show more than 2 lines.
6. Keep each caption on screen for at least **0.80 seconds**, even if the spoken line is shorter. If the line is shorter than 0.80 seconds, hold the caption until 0.80 seconds, unless the next caption must start.

## Caption wording

- Captions should match the spoken words.
- You may drop tiny filler words such as "um".
- Do not rewrite the sentence into a different claim.
- Write numbers the way they are spoken in that line. If the voice says "sixteen to two", the caption can say `16-2` only if a stat card is also showing `16-2`. Otherwise keep the spoken wording.
- Keep player names spelled the same way every time.

## Other on-screen text

| Text type | Size at 1080p | Position | Max time on screen |
| --- | --- | --- | --- |
| Hook title | **84 to 96 px** | Center, or upper-middle | First **2.4 to 3.0 seconds** |
| Section label, such as `TENNIS` | **28 px** | Top-left, 64 px from top, 72 px from left | **2.0 to 3.5 seconds** |
| Caption | **52 px** | Bottom center | Length of the spoken line |
| Small source or date label | **24 px** | Top-right | Up to **4.0 seconds** |

## Safe area

Keep all text inside the title-safe area:

- 1080p: **72 px** from every edge
- 720p: **48 px** from every edge

Do not put captions over a face, a ball, a car number, or a score if you can place them in the lower third instead.

## Contrast

- White text needs a dark bar, a dark outline, or a dark shadow.
- Do not put white text on a bright sky, a white jersey, or a pale court line without a bar.
- Minimum contrast: the text must stay readable on a phone screen.

## Sports commentary notes

- Put the sport name in a small top-left label when the sport changes: `TENNIS`, `BASKETBALL`, `FOOTBALL`, `RACING`.
- Keep captions shorter on stat beats so the number can be read.
- If a stat card is on the right, keep captions in the bottom center. Do not move captions to the right.

## Checklist

- [ ] Captions are bold, high contrast, and inside the safe area.
- [ ] No caption is longer than 2 lines or 42 characters per line.
- [ ] Captions start and stop with the spoken line.
- [ ] Hook title is larger than captions and leaves before the first topic beat ends.
- [ ] Text sizes are scaled if the video is not 1920×1080.
