#!/usr/bin/env python3
"""Render a Commentary sample edit plan into an MP4.

The renderer draws placeholder pictures and generates placeholder audio.
It needs Python, Pillow, NumPy, and FFmpeg. espeak-ng is optional.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
SPORT_COLORS = {
    "tennis": (60, 179, 113),
    "basketball": (232, 119, 34),
    "football": (76, 154, 42),
    "racing": (215, 38, 61),
    "general": (245, 197, 66),
}


def die(message: str) -> None:
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def require_tool(name: str) -> None:
    if shutil.which(name) is None:
        die(f"{name} was not found. Install FFmpeg and make sure {name} is on PATH.")


def load_font(size: int, bold: bool = True) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = []
    if bold:
        candidates.extend(
            [
                "/usr/share/fonts/truetype/macos/Inter-Bold.ttf",
                "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            ]
        )
    else:
        candidates.extend(
            [
                "/usr/share/fonts/truetype/macos/Inter-Regular.ttf",
                "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            ]
        )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def hex_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def db_to_amp(db: float) -> float:
    return 10 ** (db / 20.0)


def wrap_caption(text: str, max_chars: int = 42) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = word if not current else f"{current} {word}"
        if len(trial) <= max_chars:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines[:2]


def draw_centered(draw: ImageDraw.ImageDraw, text: str, y: int, font, fill, width: int) -> None:
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    draw.text(((width - text_w) / 2, y), text, font=font, fill=fill)


def make_base(width: int, height: int, color: tuple[int, int, int]) -> Image.Image:
    return Image.new("RGB", (width, height), color)


def paint_hook(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(11, 18, 32))
    draw.rectangle((0, int(h * 0.78), w, h), fill=(18, 28, 48))
    for i in range(8):
        x = int(w * (0.08 + i * 0.12))
        draw.line((x, 0, x - 80, h), fill=(28, 42, 68), width=3)
    draw.rectangle((int(w * 0.18), int(h * 0.16), int(w * 0.82), int(h * 0.20)), fill=(245, 197, 66))
    draw.rectangle((int(w * 0.18), int(h * 0.78), int(w * 0.82), int(h * 0.82)), fill=(245, 197, 66))


def paint_tennis(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(27, 92, 58))
    margin_x, margin_y = int(w * 0.12), int(h * 0.12)
    draw.rectangle((margin_x, margin_y, w - margin_x, h - margin_y), outline=(236, 236, 220), width=6)
    draw.line((w // 2, margin_y, w // 2, h - margin_y), fill=(236, 236, 220), width=4)
    draw.rectangle(
        (int(w * 0.28), int(h * 0.28), int(w * 0.72), int(h * 0.72)),
        outline=(236, 236, 220),
        width=4,
    )
    draw.ellipse((int(w * 0.62), int(h * 0.42), int(w * 0.66), int(h * 0.48)), fill=(220, 230, 70))


def paint_tennis_card(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(16, 36, 28))
    draw.rectangle((int(w * 0.08), int(h * 0.12), int(w * 0.46), int(h * 0.88)), fill=(32, 92, 64))
    cx, cy = int(w * 0.27), int(h * 0.42)
    draw.ellipse((cx - 54, cy - 70, cx + 54, cy + 38), fill=(232, 214, 186))
    draw.polygon(
        [(cx - 90, int(h * 0.86)), (cx + 90, int(h * 0.86)), (cx + 50, cy + 50), (cx - 50, cy + 50)],
        fill=(236, 236, 236),
    )
    font = load_font(max(26, h // 18), bold=True)
    small = load_font(max(16, h // 32), bold=True)
    draw.text((int(w * 0.52), int(h * 0.34)), "ALEX RIVERA", font=font, fill=(255, 255, 255))
    draw.text((int(w * 0.52), int(h * 0.46)), "MATCH POINT SAVED", font=small, fill=(245, 197, 66))
    draw.text((int(w * 0.52), int(h * 0.56)), "THIRD SET", font=small, fill=(180, 210, 190))


def paint_basketball(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(176, 112, 58))
    draw.rectangle((int(w * 0.08), int(h * 0.08), int(w * 0.92), int(h * 0.92)), outline=(245, 230, 200), width=6)
    draw.ellipse((int(w * 0.38), int(h * 0.32), int(w * 0.62), int(h * 0.68)), outline=(245, 230, 200), width=5)
    draw.rectangle((int(w * 0.38), int(h * 0.08), int(w * 0.62), int(h * 0.38)), outline=(245, 230, 200), width=5)
    draw.ellipse((int(w * 0.47), int(h * 0.16), int(w * 0.53), int(h * 0.24)), outline=(232, 119, 34), width=5)
    draw.ellipse((int(w * 0.58), int(h * 0.58), int(w * 0.63), int(h * 0.66)), fill=(232, 119, 34))


def paint_basketball_score(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(18, 16, 22))
    draw.rounded_rectangle((int(w * 0.12), int(h * 0.18), int(w * 0.88), int(h * 0.82)), radius=24, fill=(28, 24, 34))
    font = load_font(max(28, h // 14), bold=True)
    small = load_font(max(16, h // 30), bold=True)
    draw_centered(draw, "HOME  86", int(h * 0.30), font, (255, 255, 255), w)
    draw_centered(draw, "AWAY  84", int(h * 0.48), font, (232, 119, 34), w)
    draw_centered(draw, "4TH  ·  16-2 RUN", int(h * 0.66), small, (245, 197, 66), w)


def paint_football(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(34, 110, 48))
    for i in range(11):
        x = int(w * (0.08 + i * 0.084))
        draw.line((x, int(h * 0.12), x, int(h * 0.88)), fill=(230, 230, 220), width=3)
    draw.rectangle((int(w * 0.08), int(h * 0.12), int(w * 0.92), int(h * 0.88)), outline=(230, 230, 220), width=6)
    draw.ellipse((int(w * 0.46), int(h * 0.44), int(w * 0.54), int(h * 0.56)), outline=(230, 230, 220), width=4)
    draw.polygon(
        [
            (int(w * 0.62), int(h * 0.48)),
            (int(w * 0.70), int(h * 0.50)),
            (int(w * 0.62), int(h * 0.52)),
        ],
        fill=(120, 72, 36),
    )


def paint_racing(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(28, 32, 38))
    draw.polygon(
        [
            (int(w * 0.08), int(h * 0.70)),
            (int(w * 0.28), int(h * 0.28)),
            (int(w * 0.72), int(h * 0.22)),
            (int(w * 0.92), int(h * 0.62)),
            (int(w * 0.70), int(h * 0.82)),
            (int(w * 0.22), int(h * 0.84)),
        ],
        fill=(54, 58, 64),
    )
    draw.arc((int(w * 0.18), int(h * 0.18), int(w * 0.86), int(h * 0.86)), 200, 40, fill=(215, 38, 61), width=10)
    draw.rectangle((int(w * 0.58), int(h * 0.46), int(w * 0.66), int(h * 0.52)), fill=(245, 197, 66))
    draw.rectangle((int(w * 0.50), int(h * 0.50), int(w * 0.57), int(h * 0.56)), fill=(220, 220, 220))


def paint_recap(img: Image.Image) -> None:
    draw = ImageDraw.Draw(img)
    w, h = img.size
    draw.rectangle((0, 0, w, h), fill=(11, 18, 32))
    tiles = [
        ((0.10, 0.14, 0.48, 0.46), (27, 92, 58), "TENNIS"),
        ((0.52, 0.14, 0.90, 0.46), (176, 112, 58), "BASKETBALL"),
        ((0.10, 0.50, 0.48, 0.82), (34, 110, 48), "FOOTBALL"),
        ((0.52, 0.50, 0.90, 0.82), (54, 58, 64), "RACING"),
    ]
    font = load_font(max(18, h // 28), bold=True)
    for (x1, y1, x2, y2), color, label in tiles:
        box = (int(w * x1), int(h * y1), int(w * x2), int(h * y2))
        draw.rounded_rectangle(box, radius=16, fill=color)
        draw.text((box[0] + 18, box[1] + 16), label, font=font, fill=(255, 255, 255))


SCENE_PAINTERS = {
    "hook-board": paint_hook,
    "tennis-court": paint_tennis,
    "tennis-card": paint_tennis_card,
    "basketball-court": paint_basketball,
    "basketball-score": paint_basketball_score,
    "football-field": paint_football,
    "racing-track": paint_racing,
    "recap-board": paint_recap,
}


def make_scene(scene: str, width: int, height: int) -> Image.Image:
    img = make_base(width, height, (11, 18, 32))
    painter = SCENE_PAINTERS.get(scene)
    if painter is None:
        die(f"Unknown scene '{scene}'.")
    painter(img)
    return img


def ken_burns(still: Image.Image, progress: float, motion: dict, out_w: int, out_h: int) -> Image.Image:
    zoom = lerp(float(motion.get("zoom_start", 1.0)), float(motion.get("zoom_end", 1.08)), progress)
    zoom = clamp(zoom, 1.0, 1.18)
    scaled_w = max(out_w, int(round(out_w * zoom)))
    scaled_h = max(out_h, int(round(out_h * zoom)))
    scaled = still.resize((scaled_w, scaled_h), Image.Resampling.LANCZOS)
    max_x = scaled_w - out_w
    max_y = scaled_h - out_h
    pan = motion.get("pan", "center")
    if pan == "left-to-right":
        x = lerp(0, max_x, progress)
        y = max_y * 0.50
    elif pan == "right-to-left":
        x = lerp(max_x, 0, progress)
        y = max_y * 0.50
    elif pan == "up":
        x = max_x * 0.50
        y = lerp(max_y, 0, progress)
    else:
        x = max_x * 0.50
        y = max_y * 0.50
    x = int(round(clamp(x, 0, max_x)))
    y = int(round(clamp(y, 0, max_y)))
    cropped = scaled.crop((x, y, x + out_w, y + out_h))
    if cropped.size != (out_w, out_h):
        cropped = cropped.resize((out_w, out_h), Image.Resampling.LANCZOS)
    return cropped


def find_shot(shots: list[dict], t: float) -> dict:
    for shot in shots:
        if shot["start"] <= t < shot["end"] or (t >= shot["end"] and shot is shots[-1]):
            return shot
    return shots[-1]


def shot_progress(shot: dict, t: float) -> float:
    length = max(0.001, shot["end"] - shot["start"])
    return clamp((t - shot["start"]) / length, 0.0, 1.0)


def active_overlays(overlays: list[dict], t: float) -> list[dict]:
    return [item for item in overlays if item["start"] <= t < item["end"]]


def fade_alpha(item: dict, t: float, fps: int, frames: int) -> float:
    fade = frames / fps
    into = (t - item["start"]) / fade if fade else 1.0
    out = (item["end"] - t) / fade if fade else 1.0
    return clamp(min(into, out, 1.0), 0.0, 1.0)


def draw_overlays(frame: Image.Image, overlays: list[dict], t: float, fps: int) -> Image.Image:
    img = frame.convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    w, h = img.size
    scale = w / 1280.0

    for item in overlays:
        kind = item["type"]
        if kind == "caption":
            fade_frames = 2
        elif kind == "name_tag":
            fade_frames = 8
        else:
            fade_frames = 4
        alpha = fade_alpha(item, t, fps, fade_frames)
        if alpha <= 0:
            continue
        sport = item.get("sport", "general")
        accent = SPORT_COLORS.get(sport, SPORT_COLORS["general"])

        if kind == "hook_title":
            font = load_font(int(60 * scale), bold=True)
            text = item["text"]
            bbox = draw.textbbox((0, 0), text, font=font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            x = (w - tw) / 2
            y = h * 0.38
            pad = int(18 * scale)
            draw.rounded_rectangle(
                (x - pad, y - pad, x + tw + pad, y + th + pad),
                radius=12,
                fill=(11, 18, 32, int(180 * alpha)),
            )
            draw.text((x, y), text, font=font, fill=(255, 255, 255, int(255 * alpha)))

        elif kind == "caption":
            font = load_font(int(35 * scale), bold=True)
            lines = wrap_caption(item["text"])
            line_h = int(42 * scale)
            block_h = line_h * len(lines) + int(16 * scale)
            bar_top = h - int(48 * scale) - block_h
            draw.rectangle((0, bar_top, w, h), fill=(0, 0, 0, int(178 * alpha)))
            for i, line in enumerate(lines):
                bbox = draw.textbbox((0, 0), line, font=font)
                tw = bbox[2] - bbox[0]
                draw.text(
                    ((w - tw) / 2, bar_top + int(8 * scale) + i * line_h),
                    line,
                    font=font,
                    fill=(255, 255, 255, int(255 * alpha)),
                )

        elif kind == "sport_label":
            font = load_font(int(20 * scale), bold=True)
            text = item["text"]
            x, y = int(48 * scale), int(36 * scale)
            bbox = draw.textbbox((0, 0), text, font=font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            draw.rounded_rectangle(
                (x, y, x + tw + int(24 * scale), y + th + int(14 * scale)),
                radius=8,
                fill=(*accent, int(230 * alpha)),
            )
            draw.text((x + int(12 * scale), y + int(6 * scale)), text, font=font, fill=(11, 18, 32, int(255 * alpha)))

        elif kind == "name_tag":
            name_font = load_font(int(24 * scale), bold=True)
            role_font = load_font(int(15 * scale), bold=True)
            x = int(48 * scale)
            tag_w = int(300 * scale)
            tag_h = int(62 * scale)
            y = h - int(48 * scale) - int(128 * scale) - tag_h
            draw.rounded_rectangle((x, y, x + tag_w, y + tag_h), radius=8, fill=(11, 18, 32, int(224 * alpha)))
            draw.rectangle((x, y, x + int(6 * scale), y + tag_h), fill=(*accent, int(255 * alpha)))
            draw.text((x + int(18 * scale), y + int(8 * scale)), item["name"], font=name_font, fill=(255, 255, 255, int(255 * alpha)))
            draw.text((x + int(18 * scale), y + int(34 * scale)), item["role"], font=role_font, fill=(245, 197, 66, int(255 * alpha)))

        elif kind == "stat":
            value_font = load_font(int(43 * scale), bold=True)
            label_font = load_font(int(15 * scale), bold=True)
            card_w = int(240 * scale)
            card_h = int(112 * scale)
            x = w - int(48 * scale) - card_w
            y = int(48 * scale)
            draw.rounded_rectangle((x, y, x + card_w, y + card_h), radius=10, fill=(11, 18, 32, int(230 * alpha)))
            draw.rectangle((x, y, x + card_w, y + int(6 * scale)), fill=(*accent, int(255 * alpha)))
            draw.text((x + int(16 * scale), y + int(18 * scale)), str(item["value"]), font=value_font, fill=(255, 255, 255, int(255 * alpha)))
            draw.text((x + int(16 * scale), y + int(74 * scale)), item["label"], font=label_font, fill=(245, 197, 66, int(255 * alpha)))

    return Image.alpha_composite(img, overlay).convert("RGB")


def write_wav(path: Path, samples: np.ndarray, sample_rate: int = 48000) -> None:
    clipped = np.clip(samples, -1.0, 1.0)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(sample_rate)
        handle.writeframes(pcm.tobytes())


def read_wav_mono(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path), "rb") as handle:
        channels = handle.getnchannels()
        sample_rate = handle.getframerate()
        frames = handle.readframes(handle.getnframes())
        audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
        if channels > 1:
            audio = audio.reshape(-1, channels).mean(axis=1)
    return audio, sample_rate


def resample_linear(audio: np.ndarray, src_rate: int, dst_rate: int) -> np.ndarray:
    if src_rate == dst_rate:
        return audio
    duration = len(audio) / src_rate
    dst_len = int(round(duration * dst_rate))
    src_x = np.linspace(0.0, 1.0, num=len(audio), endpoint=False)
    dst_x = np.linspace(0.0, 1.0, num=dst_len, endpoint=False)
    return np.interp(dst_x, src_x, audio).astype(np.float32)


def synth_voice_line(text: str, sample_rate: int = 48000) -> np.ndarray:
    # Fallback placeholder voice: one short tone burst per word.
    words = max(1, len(text.split()))
    pieces = []
    for i in range(words):
        dur = 0.16
        t = np.linspace(0, dur, int(sample_rate * dur), endpoint=False)
        freq = 180 + (i % 5) * 18
        env = np.hanning(len(t))
        pieces.append(0.28 * env * np.sin(2 * math.pi * freq * t))
        pieces.append(np.zeros(int(sample_rate * 0.05)))
    return np.concatenate(pieces).astype(np.float32)


def make_voice_line(text: str, voice: str, speed: int, work: Path, index: int) -> np.ndarray:
    sample_rate = 48000
    if shutil.which("espeak-ng"):
        raw = work / f"vo_{index:02d}_raw.wav"
        subprocess.check_call(
            ["espeak-ng", "-v", voice, "-s", str(speed), "-w", str(raw), text],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        audio, src_rate = read_wav_mono(raw)
        return resample_linear(audio, src_rate, sample_rate)
    return synth_voice_line(text, sample_rate)


def make_music(duration: float, sample_rate: int = 48000) -> np.ndarray:
    n = int(duration * sample_rate)
    t = np.arange(n) / sample_rate
    pad = 0.18 * np.sin(2 * math.pi * 110 * t) + 0.12 * np.sin(2 * math.pi * 164.81 * t)
    pulse = 0.10 * np.sin(2 * math.pi * 55 * t) * (0.55 + 0.45 * np.sin(2 * math.pi * 2.0 * t))
    hat = 0.015 * np.random.default_rng(7).normal(0, 1, n) * ((np.sin(2 * math.pi * 4.0 * t) > 0.7).astype(np.float32))
    music = pad + pulse + hat
    fade = int(0.2 * sample_rate)
    music[:fade] *= np.linspace(0, 1, fade)
    return music.astype(np.float32)


def make_sfx(kind: str, sample_rate: int = 48000) -> np.ndarray:
    if kind == "whoosh":
        n = int(0.28 * sample_rate)
        noise = np.random.default_rng(3).normal(0, 1, n)
        env = np.hanning(n)
        kernel = np.ones(24) / 24
        smooth = np.convolve(noise, kernel, mode="same")
        return (0.7 * env * smooth).astype(np.float32)
    if kind == "hit":
        n = int(0.16 * sample_rate)
        t = np.arange(n) / sample_rate
        env = np.exp(-t * 18)
        return (0.9 * env * np.sin(2 * math.pi * 90 * t)).astype(np.float32)
    n = int(0.36 * sample_rate)
    t = np.arange(n) / sample_rate
    env = np.exp(-t * 8)
    tone = np.sin(2 * math.pi * 196 * t) + 0.5 * np.sin(2 * math.pi * 294 * t)
    return (0.7 * env * tone).astype(np.float32)


def overlay_mono(dest: np.ndarray, src: np.ndarray, start_sec: float, gain: float, sample_rate: int) -> None:
    start = int(start_sec * sample_rate)
    end = min(len(dest), start + len(src))
    if start >= len(dest) or end <= start:
        return
    dest[start:end] += src[: end - start] * gain


def duck_music(music: np.ndarray, voice: np.ndarray, duck_db: float, attack_ms: int, release_ms: int, sample_rate: int) -> np.ndarray:
    window = max(1, int(0.02 * sample_rate))
    envelope = np.convolve(np.abs(voice), np.ones(window) / window, mode="same")
    speaking = envelope > 0.02
    target = np.where(speaking, db_to_amp(-duck_db), 1.0)
    attack = max(1, int(sample_rate * attack_ms / 1000))
    release = max(1, int(sample_rate * release_ms / 1000))
    gain = np.ones_like(target)
    current = 1.0
    for i, goal in enumerate(target):
        coeff = 1.0 / (attack if goal < current else release)
        current += (goal - current) * coeff
        gain[i] = current
    return music * gain


def build_audio(plan: dict, work: Path) -> Path:
    sample_rate = 48000
    duration = float(plan["duration_sec"])
    n = int(round(duration * sample_rate))
    voice = np.zeros(n, dtype=np.float32)
    vo = plan["voiceover"]
    for i, line in enumerate(vo["lines"], start=1):
        clip = make_voice_line(line["text"], vo.get("voice", "en-us"), int(vo.get("speed_wpm", 158)), work, i)
        peak = np.max(np.abs(clip)) or 1.0
        clip = clip / peak * db_to_amp(-2.0)
        overlay_mono(voice, clip, float(line["start"]), 1.0, sample_rate)

    music_cfg = plan["audio"]["music"]
    music = make_music(duration, sample_rate)
    music *= db_to_amp(float(music_cfg.get("pause_db", -22))) / (np.max(np.abs(music)) or 1.0)
    music = duck_music(
        music,
        voice,
        float(music_cfg.get("duck_db", 9)),
        int(music_cfg.get("attack_ms", 80)),
        int(music_cfg.get("release_ms", 250)),
        sample_rate,
    )
    fade_out = int(float(music_cfg.get("fade_out_sec", 0.8)) * sample_rate)
    if fade_out > 0:
        music[-fade_out:] *= np.linspace(1, 0, fade_out)

    sfx = np.zeros(n, dtype=np.float32)
    for item in plan["audio"].get("sfx", []):
        clip = make_sfx(item["type"], sample_rate)
        overlay_mono(sfx, clip, float(item["at"]), db_to_amp(float(item.get("level_db", -16))), sample_rate)

    mix = voice + music + sfx
    peak = np.max(np.abs(mix)) or 1.0
    limit = db_to_amp(-1.0)
    if peak > limit:
        mix *= limit / peak
    stereo = np.stack([mix, mix], axis=1)
    path = work / "mix.wav"
    write_wav(path, stereo, sample_rate)
    return path


def render_frames(plan: dict, stills: dict[str, Image.Image]) -> subprocess.Popen:
    width = int(plan["width"])
    height = int(plan["height"])
    fps = int(plan["fps"])
    duration = float(plan["duration_sec"])
    nframes = int(round(duration * fps))
    shots = plan["shots"]
    overlays = plan["overlays"]

    output = Path(plan["_output"])
    audio_path = Path(plan["_audio"])
    export = plan.get("export", {})
    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{width}x{height}",
        "-r",
        str(fps),
        "-i",
        "-",
        "-i",
        str(audio_path),
        "-c:v",
        "libx264",
        "-profile:v",
        "high",
        "-pix_fmt",
        "yuv420p",
        "-crf",
        str(export.get("crf", 28)),
        "-preset",
        "medium",
        "-c:a",
        "aac",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-b:a",
        str(export.get("audio_bitrate", "96k")),
        "-movflags",
        "+faststart",
        "-shortest",
        str(output),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    prev_picture = None
    try:
        for i in range(nframes):
            t = i / fps
            shot = find_shot(shots, t)
            picture = ken_burns(stills[shot["id"]], shot_progress(shot, t), shot.get("motion", {}), width, height)
            transition = shot.get("transition_in", {"type": "cut"})
            if (
                transition.get("type") == "crossfade"
                and prev_picture is not None
                and t < shot["start"] + (int(transition.get("frames", 6)) / fps)
            ):
                frames = max(1, int(transition.get("frames", 6)))
                alpha = clamp((t - shot["start"]) * fps / frames, 0.0, 1.0)
                picture = Image.blend(prev_picture, picture, alpha)
            frame = draw_overlays(picture, active_overlays(overlays, t), t, fps)
            if frame.size != (width, height):
                die(f"Frame size {frame.size} does not match {width}x{height} at t={t:.2f}s.")
            proc.stdin.write(frame.tobytes())
            prev_picture = picture
            if i % fps == 0:
                print(f"Rendered {t:5.1f}s / {duration:.1f}s")
    finally:
        proc.stdin.close()
    return proc


def probe(path: Path) -> dict:
    result = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration,size",
            "-show_entries",
            "stream=codec_type,codec_name,width,height,avg_frame_rate",
            "-of",
            "json",
            str(path),
        ],
        text=True,
    )
    return json.loads(result)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a Commentary sample edit plan to MP4.")
    parser.add_argument("edit_plan", help="Path to edit-plan.json")
    args = parser.parse_args()

    require_tool("ffmpeg")
    require_tool("ffprobe")

    plan_path = Path(args.edit_plan).resolve()
    if not plan_path.exists():
        die(f"Edit plan not found: {plan_path}")
    plan = json.loads(plan_path.read_text(encoding="utf-8"))

    WORK.mkdir(parents=True, exist_ok=True)
    output = plan_path.parent / plan.get("export", {}).get("output", "commentary-30s.mp4")
    plan["_output"] = str(output)

    print("Generating placeholder pictures...")
    stills = {}
    for shot in plan["shots"]:
        stills[shot["id"]] = make_scene(shot["scene"], int(plan["width"]), int(plan["height"]))

    print("Generating placeholder audio...")
    audio_path = build_audio(plan, WORK)
    plan["_audio"] = str(audio_path)

    print("Rendering frames and encoding MP4...")
    proc = render_frames(plan, stills)
    stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    code = proc.wait()
    if code != 0:
        die(f"FFmpeg failed:\n{stderr[-2000:]}")

    info = probe(output)
    duration = float(info["format"]["duration"])
    size_mb = int(info["format"]["size"]) / (1024 * 1024)
    print(f"Wrote {output}")
    print(f"Duration: {duration:.2f}s")
    print(f"Size: {size_mb:.2f} MB")
    max_mb = float(plan.get("export", {}).get("max_file_size_mb", 5))
    if size_mb > max_mb:
        die(f"Sample is {size_mb:.2f} MB, which is over the {max_mb:.0f} MB limit.")


if __name__ == "__main__":
    main()
