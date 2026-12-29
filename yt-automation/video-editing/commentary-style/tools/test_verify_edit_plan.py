#!/usr/bin/env python3
"""Regression checks for verify_edit_plan.py."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
VERIFIER = TOOLS / "verify_edit_plan.py"
EXAMPLE = TOOLS / "example-edit-plan.json"


def run_plan(plan: dict) -> subprocess.CompletedProcess[str]:
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as handle:
        json.dump(plan, handle)
        path = handle.name
    try:
        return subprocess.run(
            [sys.executable, str(VERIFIER), path],
            check=False,
            capture_output=True,
            text=True,
        )
    finally:
        Path(path).unlink(missing_ok=True)


class VerifyEditPlanTests(unittest.TestCase):
    def setUp(self) -> None:
        self.plan = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_example_plan_passes(self) -> None:
        result = subprocess.run(
            [sys.executable, str(VERIFIER), str(EXAMPLE)],
            check=False,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Edit plan passed", result.stdout)

    def test_overlay_spam_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        for clip in plan["clips"]:
            clip["floating_overlay"] = True
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("floating overlay", result.stdout)

    def test_hallucinated_stat_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["clips"][1]["on_screen_text"] = ["180K+ VIEWS"]
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("180K+", result.stdout)

    def test_reuse_without_mirror_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        reused = copy.deepcopy(plan["clips"][0])
        reused["id"] = "open-speak-reuse"
        reused["start"] = 30.0
        reused["mirrored"] = False
        reused["distinct_visual_treatment"] = False
        plan["clips"].append(reused)
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("mirrored", result.stdout)

    def test_watch_clip_still_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["clips"][1]["narration_says_watch_clip"] = True
        plan["clips"][1]["media_type"] = "photo"
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("watch the clip", result.stdout)

    def test_synthetic_sfx_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["audio"]["synthetic_sfx"] = True
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Synthetic sound effects", result.stdout)

    def test_cartoon_graphic_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["text"]["literal_cartoon_replacing_real_footage"] = True
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("cartoon", result.stdout)

    def test_generic_venue_padding_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["visual"]["generic_venue_padding"] = True
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("generic venue", result.stdout)

    def test_muted_real_ambient_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["audio"]["keep_real_clip_ambient_audio"] = False
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ambient audio", result.stdout)

    def test_missing_opening_graphic_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["clips"][1]["graphic_moment"] = False
        plan["clips"][1]["on_screen_text"] = []
        plan["clips"][1]["floating_overlay"] = False
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("First 30 seconds", result.stdout)

    def test_too_many_opening_graphics_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        for index, start in enumerate((18.0, 24.0), start=1):
            extra = copy.deepcopy(plan["clips"][0])
            extra["id"] = f"open-graphic-{index}"
            extra["source_id"] = f"open-graphic-source-{index}"
            extra["start"] = start
            extra["speaking"] = False
            extra["duration_sec"] = 3.0
            extra["graphic_moment"] = True
            extra["on_screen_text"] = ["NO. 15"]
            plan["clips"].append(extra)
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("First 30 seconds", result.stdout)

    def test_too_many_mid_graphics_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        for index, start in enumerate((40.0, 55.0, 70.0), start=1):
            extra = copy.deepcopy(plan["clips"][3])
            extra["id"] = f"mid-graphic-{index}"
            extra["source_id"] = f"mid-graphic-source-{index}"
            extra["start"] = start
            extra["graphic_moment"] = True
            extra["on_screen_text"] = ["NO. 15"]
            plan["clips"].append(extra)
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("0:30 to 2:00", result.stdout)

    def test_rest_graphics_too_frequent_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        for index, start in enumerate((130.0, 150.0), start=1):
            extra = copy.deepcopy(plan["clips"][3])
            extra["id"] = f"rest-graphic-{index}"
            extra["source_id"] = f"rest-graphic-source-{index}"
            extra["start"] = start
            extra["graphic_moment"] = True
            extra["on_screen_text"] = ["NO. 15"]
            plan["clips"].append(extra)
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("After 2:00", result.stdout)

    def test_non_16x9_without_blurred_sides_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["clips"][2]["layout"] = "full_frame"
        plan["clips"][2]["blurred_side_fill"] = False
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("blurred-side fill", result.stdout)

    def test_stretched_subject_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["clips"][2]["stretched"] = True
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("stretch", result.stdout)

    def test_still_without_ken_burns_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["clips"][3]["ken_burns"] = ""
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Ken Burns", result.stdout)

    def test_missing_creative_outline_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["workflow"]["creative_editing_outline_drafted"] = False
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Creative Editing Outline", result.stdout)

    def test_missing_backup_alternative_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["creative_outline"]["beats"][0]["backup"] = ""
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("backup alternative", result.stdout)

    def test_vague_backup_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["creative_outline"]["beats"][1]["backup"] = "TBD"
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("backup alternative", result.stdout)

    def test_assemble_before_outline_approval_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["workflow"]["user_approved_outline"] = False
        plan["workflow"]["assembled_or_rendered_before_outline_approval"] = True
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("approval", result.stdout)

    def test_explicit_skip_outline_review_passes(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["workflow"]["outline_presented_for_user_review"] = False
        plan["workflow"]["user_approved_outline"] = False
        plan["workflow"]["user_explicitly_skipped_outline_review"] = True
        plan["workflow"]["assembled_or_rendered_before_outline_approval"] = True
        result = run_plan(plan)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Edit plan passed", result.stdout)

    def test_outline_missing_first_30s_detail_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["creative_outline"]["detail_first_30s"] = "section_blocks"
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("first 30 seconds", result.stdout)

    def test_clip_missing_from_outline_fails(self) -> None:
        plan = copy.deepcopy(self.plan)
        plan["creative_outline"]["beats"] = [
            beat for beat in plan["creative_outline"]["beats"] if beat["id"] != "star-still-1"
        ]
        result = run_plan(plan)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("missing from the Creative Editing Outline", result.stdout)


if __name__ == "__main__":
    unittest.main()
