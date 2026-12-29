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
FULL_SCREEN_LAYOUTS = {"full_frame", "full_screen"}
BLURRED_SIDE_LAYOUTS = {"blurred_side_fill", "blurred_mirror"}
GRAPHIC_LAYOUTS = {"motion_graphic", "explainer", "emphasis_text", "lower_third"}
STILL_MEDIA_TYPES = {"photo", "still", "image"}
KEN_BURNS_MOVES = {"zoom_in", "zoom_out", "zoom-in", "zoom-out"}
STRETCHED_LAYOUTS = {"stretched_blur", "stretched", "distort"}
FIRST_30S = 30.0
TWO_MINUTES = 120.0
REST_GRAPHIC_GAP_SEC = 60.0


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


def is_still(clip: dict) -> bool:
    return str(clip.get("media_type", "")).lower() in STILL_MEDIA_TYPES


def is_graphic_moment(clip: dict) -> bool:
    if clip.get("graphic_moment") is True:
        return True
    if clip.get("on_screen_text"):
        return True
    return str(clip.get("layout", "")) in GRAPHIC_LAYOUTS


def plan_duration(plan: dict, clips: list[dict]) -> float:
    if plan.get("duration_sec") is not None:
        return float(plan["duration_sec"])
    ends = [float(clip.get("start", 0)) + float(clip.get("duration_sec", 0)) for clip in clips]
    return max(ends) if ends else 0.0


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

    graphics_frequency = plan.get("graphics_frequency", {})
    if graphics_frequency.get("effort_first_30s_percent") != 70:
        errors.append("Graphic effort in the first 30 seconds must be 70%.")
    if graphics_frequency.get("effort_30s_to_2min_percent") != 20:
        errors.append("Graphic effort from 0:30 to 2:00 must be 20%.")
    if graphics_frequency.get("effort_rest_percent") != 10:
        errors.append("Graphic effort after 2:00 must be 10%.")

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
    if layout.get("crude_flat_box_framing") is not False:
        errors.append("Crude flat-box framing is not allowed.")
    if layout.get("stretch_or_distort_subject") is not False:
        errors.append("Do not stretch or distort the subject to fill 16:9.")
    if layout.get("full_screen_16x9_default") is not True:
        errors.append("Default most video clips and still images to clean full-screen 16:9.")
    if layout.get("still_image_ken_burns") is not True:
        errors.append("Still images must use a smooth Ken Burns zoom-in or zoom-out.")
    if layout.get("non_16x9_blurred_side_fill") is not True:
        errors.append("Non-16:9 clips and images must use clean blurred-side fill.")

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
    widescreen_count = 0
    widescreen_fullscreen_count = 0
    graphic_starts: list[float] = []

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
        if clip_layout in STRETCHED_LAYOUTS or clip.get("stretched") is True or clip.get("subject_distorted") is True:
            errors.append(f"{clip_id}: do not stretch or distort the subject.")
        if clip.get("literal_cartoon_graphic") is True:
            errors.append(f"{clip_id}: do not replace real footage with a literal cartoon or icon graphic.")
        if clip.get("real_ambient_muted") is True:
            errors.append(f"{clip_id}: do not mute the real clip's ambient audio.")

        if aspect == "16:9":
            widescreen_count += 1
            if clip_layout in FULL_SCREEN_LAYOUTS:
                widescreen_fullscreen_count += 1
        else:
            if clip_layout not in BLURRED_SIDE_LAYOUTS:
                errors.append(
                    f"{clip_id}: non-16:9 assets must use clean blurred-side fill with a sharp unstretched center."
                )
            if clip.get("blurred_side_fill") is False:
                errors.append(f"{clip_id}: non-16:9 assets must fill the sides with a blurred copy of the same asset.")
            if clip.get("center_sharp_unstretched") is False:
                errors.append(f"{clip_id}: keep the non-16:9 center sharp and unstretched.")

        if is_still(clip):
            ken_burns = str(clip.get("ken_burns", "")).lower()
            if ken_burns not in KEN_BURNS_MOVES:
                errors.append(
                    f"{clip_id}: still images must use a smooth Ken Burns zoom-in toward center or zoom-out."
                )
            if clip.get("ken_burns_faces_saved") is False:
                errors.append(f"{clip_id}: Ken Burns motion must keep heads and faces inside the frame.")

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
        if is_graphic_moment(clip):
            graphic_starts.append(start)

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
    if widescreen_count and widescreen_fullscreen_count / widescreen_count <= 0.5:
        errors.append("Most 16:9 clips and still images must be clean full-screen.")

    duration_sec = plan_duration(plan, clips)
    first_graphics = [start for start in graphic_starts if start < FIRST_30S]
    mid_graphics = [start for start in graphic_starts if FIRST_30S <= start < TWO_MINUTES]
    rest_graphics = sorted(start for start in graphic_starts if start >= TWO_MINUTES)

    if duration_sec >= FIRST_30S or first_graphics or graphic_starts:
        if not 1 <= len(first_graphics) <= 2:
            errors.append(
                "First 30 seconds need 1 to 2 high-impact motion-graphic or emphasis-text moments, mixed with clean real clips."
            )
    if len(mid_graphics) > 2:
        errors.append("From 0:30 to 2:00, use at most 2 purposeful graphics, and only when a real stat, ranking, timeline, or comparison earns them.")
    if rest_graphics:
        rest_duration = max(duration_sec - TWO_MINUTES, 0.0)
        max_rest = 1 if rest_duration <= REST_GRAPHIC_GAP_SEC else int((rest_duration + REST_GRAPHIC_GAP_SEC - 1) // REST_GRAPHIC_GAP_SEC)
        if rest_duration <= 0:
            errors.append("Graphics after the video ends are not allowed.")
        elif len(rest_graphics) > max_rest:
            errors.append("After 2:00, use at most 1 graphic every 60 to 90 seconds, or only for a major turning point.")
        for earlier, later in zip(rest_graphics, rest_graphics[1:]):
            if later - earlier < REST_GRAPHIC_GAP_SEC:
                errors.append("After 2:00, graphics must be at least 60 seconds apart.")
                break

    if errors:
        fail(errors)
    print(f"Edit plan passed: {path}")


if __name__ == "__main__":
    main()
