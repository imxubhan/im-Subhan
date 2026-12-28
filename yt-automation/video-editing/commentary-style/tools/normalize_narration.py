#!/usr/bin/env python3
"""Normalize Commentary narration to -16 LUFS."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def die(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description="Normalize narration to -16 LUFS.")
    parser.add_argument("input")
    parser.add_argument("output")
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        die("ffmpeg was not found.")
    src = Path(args.input)
    if not src.exists():
        die(f"Input not found: {src}")

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(src),
        "-af",
        "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar",
        "48000",
        "-ac",
        "2",
        str(args.output),
    ]
    subprocess.check_call(cmd)
    print(f"Wrote {args.output} at -16 LUFS target")


if __name__ == "__main__":
    main()
