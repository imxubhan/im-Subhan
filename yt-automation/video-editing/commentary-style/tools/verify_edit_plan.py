#!/usr/bin/env python3
"""Check a Commentary edit plan against the agreed rules."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def fail(errors: list[str]) -> None:
    print("Edit plan failed:")
    for item in errors:
        print(f"- {item}")
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify a Commentary edit plan.")
    parser.add_argument("edit_plan")
    args = parser.parse_args()

    path = Path(args.edit_plan)
    if not path.exists():
        print(f"Error: edit plan not found: {path}", file=sys.stderr)
        sys.exit(1)

    plan = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []

    retention = plan.get("retention", {})
    if retention.get("effort_first_30s_percent") != 70:
        errors.append("First 30 seconds must carry 70% of editing effort.")
    if retention.get("effort_first_2min_percent") != 20:
        errors.append("First 2 minutes must carry 20% of editing effort.")
    if retention.get("effort_rest_percent") != 10:
        errors.append("The rest of the video must carry 10% of editing effort.")
    if retention.get("save_strong_clip_for_end") is not False:
        errors.append("Do not save a strong clip for the end.")

    audio = plan.get("audio", {})
    if audio.get("background_music") is not False:
        errors.append("Background music is not allowed.")
    if audio.get("stock_sfx") is not False:
        errors.append("Stock sound effects are not allowed.")
    if audio.get("narration_lufs") != -16:
        errors.append("Narration must be normalized to -16 LUFS.")
    for burst in audio.get("ambient_bursts", []):
        duration = float(burst.get("duration_sec", 0))
        if duration < 2 or duration > 3:
            errors.append("Ambient bursts must last 2 to 3 seconds.")

    text = plan.get("text", {})
    if text.get("narration_captions") is not False:
        errors.append("Narration captions are not allowed.")
    if text.get("speaker_name_tags") is not False:
        errors.append("Speaker name tags are not allowed.")

    clips = plan.get("clips", [])
    if not clips:
        errors.append("Edit plan needs at least one clip.")

    last_by_source: dict[str, float] = {}
    for clip in clips:
        clip_id = clip.get("id", "unknown")
        duration = float(clip.get("duration_sec", 0))
        speaking = bool(clip.get("speaking"))
        screen_break = bool(clip.get("screen_break"))
        crop = float(clip.get("crop_percent", 0))
        start = float(clip.get("start", 0))
        source_id = str(clip.get("source_id", ""))

        if speaking:
            if duration > 12:
                errors.append(f"{clip_id}: speaking clip audio cannot exceed 12 seconds.")
            if duration > 6 and not screen_break:
                errors.append(f"{clip_id}: speaking clip over 6 seconds needs a screen break.")
        elif duration > 6:
            errors.append(f"{clip_id}: standard clip cannot exceed 6 seconds.")

        if crop < 12 or crop > 20:
            errors.append(f"{clip_id}: crop must be between 12% and 20%.")
        if clip.get("faces_saved") is not True:
            errors.append(f"{clip_id}: heads and faces must stay in frame.")
        if clip.get("logo_blurred_if_needed") is not True:
            errors.append(f"{clip_id}: leftover logos or watermarks must be blurred.")

        if source_id:
            previous_end = last_by_source.get(source_id)
            if previous_end is not None:
                gap = start - previous_end
                if gap < 4:
                    errors.append(
                        f"{clip_id}: same-source clips need a 4 to 5 second visual break. Gap was {gap:.2f}s."
                    )
            last_by_source[source_id] = start + duration

    if errors:
        fail(errors)
    print(f"Edit plan passed: {path}")


if __name__ == "__main__":
    main()
