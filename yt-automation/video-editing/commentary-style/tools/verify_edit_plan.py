#!/usr/bin/env python3
"""Check a Commentary edit plan against the agreed rules."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

NUMBER_RE = re.compile(r"\d[\d,]*(?:\.\d+)?(?:[kKmMbB]\+?)?")
BAD_AMBIENT_MARKERS = ("stock", "sfx", "synthetic", "whoosh", "pop", "riser", "fake")
MAX_OVERLAY_SHARE = 0.4


def fail(errors: list[str]) -> None:
    print("Edit plan failed:")
    for item in errors:
        print(f"- {item}")
    sys.exit(1)


def fact_haystack(plan: dict) -> str:
    parts = [str(plan.get("script", ""))]
    for item in plan.get("verified_sources", []):
        parts.append(str(item))
    return "\n".join(parts)


def number_in_haystack(token: str, haystack: str) -> bool:
    hay_lower = haystack.lower()
    token_lower = token.lower()
    if token_lower in hay_lower:
        return True
    return token_lower.replace(",", "") in hay_lower.replace(",", "")


def layouts_alternate(layouts: list[str]) -> bool:
    if len(layouts) < 4:
        return False
    first, second = layouts[0], layouts[1]
    if not first or not second or first == second:
        return False
    return all(layouts[index] == (first if index % 2 == 0 else second) for index in range(len(layouts)))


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
    haystack = fact_haystack(plan)

    workflow = plan.get("workflow", {})
    if workflow.get("fact_locked_beat_sheet") is not True:
        errors.append("Lock a fact-locked beat sheet before sourcing or cutting.")
    if workflow.get("source_frame_audit") is not True:
        errors.append("Audit sourced frames before editing.")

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
    if audio.get("synthetic_sfx") is not False:
        errors.append("Synthetic sound effects are not allowed.")
    if audio.get("keep_real_clip_ambient_audio") is not True:
        errors.append("Keep the real clip's ambient audio. Do not mute it.")
    if audio.get("narration_lufs") != -16:
        errors.append("Narration must be normalized to -16 LUFS.")
    for burst in audio.get("ambient_bursts", []):
        duration = float(burst.get("duration_sec", 0))
        if duration < 2 or duration > 3:
            errors.append("Ambient bursts must last 2 to 3 seconds.")
        if burst.get("from_shown_footage") is not True:
            errors.append("Ambient bursts must come from the real audio of the footage on screen.")
        source = str(burst.get("source", "")).lower()
        if any(marker in source for marker in BAD_AMBIENT_MARKERS):
            errors.append("Ambient bursts cannot use stock, synthetic, or fake sound effects.")

    text = plan.get("text", {})
    if text.get("narration_captions") is not False:
        errors.append("Narration captions are not allowed.")
    if text.get("speaker_name_tags") is not False:
        errors.append("Speaker name tags are not allowed.")
    if text.get("textbox_badge_spam") is not False:
        errors.append("Text-box or badge spam is not allowed.")
    if text.get("on_screen_stats_verbatim") is not True:
        errors.append("On-screen stats must be copied verbatim from the script or a verified source.")
    if text.get("literal_cartoon_replacing_real_footage") is not False:
        errors.append("Do not replace real footage with a literal cartoon or icon graphic.")

    visual = plan.get("visual", {})
    if visual.get("generic_venue_padding") is not False:
        errors.append("Do not pad with generic venue B-roll when real star footage exists.")

    layout = plan.get("layout", {})
    if layout.get("robotic_alternating_template") is not False:
        errors.append("Robotic alternating layout templates are not allowed.")
    if layout.get("default_stretched_blur_padding") is not False:
        errors.append("Do not default to stretched-blur padding on every non-16:9 asset.")
    if layout.get("crude_flat_box_framing") is not False:
        errors.append("Crude flat-box framing is not allowed.")

    self_qa = plan.get("self_qa", {})
    if self_qa.get("frames_extracted_from_every_cut") is not True:
        errors.append("Extract frames or a contact sheet from every cut before delivery.")
    if self_qa.get("every_cut_visually_inspected") is not True:
        errors.append("Visually inspect every cut before delivery.")
    if self_qa.get("first_render_delivered_without_inspection") is not False:
        errors.append("Do not deliver the first unchecked render.")

    clips = plan.get("clips", [])
    if not clips:
        errors.append("Edit plan needs at least one clip.")

    last_by_source: dict[str, float] = {}
    overlay_count = 0
    layouts: list[str] = []
    stretched_blur_count = 0
    non_widescreen_count = 0
    non_widescreen_blur_count = 0

    for clip in clips:
        clip_id = clip.get("id", "unknown")
        duration = float(clip.get("duration_sec", 0))
        speaking = bool(clip.get("speaking"))
        screen_break = bool(clip.get("screen_break"))
        crop = float(clip.get("crop_percent", 0))
        start = float(clip.get("start", 0))
        source_id = str(clip.get("source_id", ""))
        clip_layout = str(clip.get("layout", ""))
        aspect = str(clip.get("aspect", "16:9"))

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
            errors.append(f"{clip_id}: every person's head and face must stay in frame.")
        if clip.get("frames_checked_for_faces") is not True:
            errors.append(f"{clip_id}: check cropped or rendered frames so no face is cut off.")
        if clip.get("logo_blurred_if_needed") is not True:
            errors.append(f"{clip_id}: leftover logos or watermarks must be blurred.")
        if clip.get("broadcast_ui_cleared") is not True:
            errors.append(f"{clip_id}: crop or blur every broadcast overlay and UI element.")
        if clip.get("visual_matches_phrase") is not True:
            errors.append(f"{clip_id}: visual must match the spoken phrase at that second.")
        if clip.get("narration_says_watch_clip") is True and clip.get("media_type") != "video":
            errors.append(f"{clip_id}: 'watch the clip' lines must show video, not a still.")
        if clip.get("narration_is_off_court") is True and clip.get("footage_kind") in {
            "on_court_match",
            "unrelated_match",
        }:
            errors.append(f"{clip_id}: do not cover off-court narration with random match B-roll.")
        if clip.get("footage_kind") in {"generic_venue", "stock_venue"}:
            errors.append(f"{clip_id}: generic venue or stock B-roll padding is not allowed.")
        if clip.get("layout") == "crude_flat_box":
            errors.append(f"{clip_id}: crude flat-box framing is not allowed.")
        if clip.get("literal_cartoon_graphic") is True:
            errors.append(f"{clip_id}: do not replace real footage with a literal cartoon or icon graphic.")
        if clip.get("real_ambient_muted") is True:
            errors.append(f"{clip_id}: do not mute the real clip's ambient audio.")

        if clip.get("floating_overlay") is True:
            overlay_count += 1
        for on_screen in clip.get("on_screen_text", []):
            for token in NUMBER_RE.findall(str(on_screen)):
                if not number_in_haystack(token, haystack):
                    errors.append(
                        f"{clip_id}: on-screen number '{token}' is not verbatim in the script or verified sources."
                    )

        if clip_layout:
            layouts.append(clip_layout)
        if clip_layout == "stretched_blur":
            stretched_blur_count += 1
        if aspect and aspect != "16:9":
            non_widescreen_count += 1
            if clip_layout == "stretched_blur":
                non_widescreen_blur_count += 1

        if source_id:
            previous_end = last_by_source.get(source_id)
            if previous_end is not None:
                gap = start - previous_end
                if gap < 4:
                    errors.append(
                        f"{clip_id}: same-source clips need a 4 to 5 second visual break. Gap was {gap:.2f}s."
                    )
                if clip.get("mirrored") is not True and clip.get("distinct_visual_treatment") is not True:
                    errors.append(
                        f"{clip_id}: reused source video must be mirrored or given a distinct visual treatment."
                    )
            last_by_source[source_id] = start + duration

    if clips and overlay_count / len(clips) > MAX_OVERLAY_SHARE:
        errors.append("Most shots must be clean visuals. Too many clips use a floating overlay.")
    if layouts_alternate(layouts):
        errors.append("Clip layouts alternate in a robotic template. Vary the shots.")
    if clips and stretched_blur_count == len(clips):
        errors.append("Do not put every clip on stretched-blur padding.")
    if non_widescreen_count and non_widescreen_blur_count == non_widescreen_count:
        errors.append("Do not default every non-16:9 asset to stretched-blur padding.")

    if errors:
        fail(errors)
    print(f"Edit plan passed: {path}")


if __name__ == "__main__":
    main()
