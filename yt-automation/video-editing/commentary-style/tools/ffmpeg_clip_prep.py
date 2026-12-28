#!/usr/bin/env python3
"""Crop, blur leftover logos, and optionally mirror a Commentary clip."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def die(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def parse_box(value: str) -> tuple[int, int, int, int]:
    parts = value.split(",")
    if len(parts) != 4:
        die(f"Blur box must be x,y,width,height. Got: {value}")
    try:
        x, y, w, h = (int(part) for part in parts)
    except ValueError:
        die(f"Blur box values must be whole numbers. Got: {value}")
    if w <= 0 or h <= 0:
        die("Blur box width and height must be greater than 0.")
    return x, y, w, h


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Prepare a Commentary clip. After crop, inspect frames so no face or broadcast UI remains cut or visible."
    )
    parser.add_argument("input")
    parser.add_argument("output")
    parser.add_argument("--crop-percent", type=float, required=True, help="Crop amount from 12 to 20.")
    parser.add_argument("--blur-box", action="append", default=[], help="Leftover logo box: x,y,width,height")
    parser.add_argument("--mirror", action="store_true", help="Mirror the clip horizontally.")
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        die("ffmpeg was not found.")
    if not 12 <= args.crop_percent <= 20:
        die("Crop percent must be between 12 and 20.")

    src = Path(args.input)
    if not src.exists():
        die(f"Input not found: {src}")

    keep = 1.0 - (args.crop_percent / 100.0)
    filters = [f"crop=iw*{keep:.4f}:ih*{keep:.4f}:(iw-ow)/2:(ih-oh)/2"]
    if args.mirror:
        filters.append("hflip")

    # Scale back to even dimensions for H.264.
    filters.append("scale=trunc(iw/2)*2:trunc(ih/2)*2")

    filter_complex = ",".join(filters)
    boxes = [parse_box(item) for item in args.blur_box]
    cmd = ["ffmpeg", "-y", "-i", str(src)]

    if boxes:
        current = "[base]"
        parts = [f"[0:v]{filter_complex}{current}"]
        for index, (x, y, w, h) in enumerate(boxes, start=1):
            blurred = f"[blur{index}]"
            out = f"[v{index}]"
            parts.append(
                f"{current}split[main{index}][tmp{index}];"
                f"[tmp{index}]crop={w}:{h}:{x}:{y},boxblur=12:1{blurred};"
                f"[main{index}]{blurred}overlay={x}:{y}{out}"
            )
            current = out
        cmd.extend(["-filter_complex", ";".join(parts), "-map", current, "-map", "0:a?"])
    else:
        cmd.extend(["-vf", filter_complex])

    cmd.extend(
        [
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(args.output),
        ]
    )
    subprocess.check_call(cmd)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
