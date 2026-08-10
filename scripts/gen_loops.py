#!/usr/bin/env python3
"""Render 6-second seamless looping videos for the 12 launch Orblings.

Each loop is a motion composite of the generated still: gentle bob / tilt /
drift / pulse / orbit matched to the Orbling's signature motion, using whole
sine cycles over the 6 s so frame 180 == frame 0 (perfect loop).
Encoded H.264 1080x1080 @ 30 fps, yuv420p.

This is the local fallback pipeline; when Grok Imagine / Veo access lands,
regenerate with prompts/imagine-video-prompts.md and overwrite the same
filenames (orbling-[name]-loop-01.mp4).
"""

import math
import os
import shutil
import subprocess
import sys

from PIL import Image, ImageEnhance

ROOT = os.path.join(os.path.dirname(__file__), "..")
STILLS = os.path.join(ROOT, "assets", "stills")
VIDEOS = os.path.join(ROOT, "assets", "videos")

FPS = 30
SECONDS = 6
FRAMES = FPS * SECONDS          # 180
SIZE = 1080
MARGIN = 1.20                   # overscan so motion never exposes edges

# name -> (motion kind, params)
MOTION = {
    "lumina": [("bob", 2, 28), ("glow", 2, 0.03)],
    "ember":  [("tilt", 2, 7), ("glow", 2, 0.03)],
    "nubi":   [("drift", 1, 36), ("glow", 1, 0.02)],
    "pip":    [("pulse", 3, 0.035), ("bob", 3, 12), ("glow", 3, 0.04)],
    "vela":   [("tilt", 1, 6), ("bob", 1, 14), ("glow", 1, 0.03)],
    "zora":   [("bob", 1, 18), ("pulse", 1, 0.015), ("glow", 1, 0.02)],
    "solu":   [("tilt", 1, 5), ("glow", 2, 0.03)],
    "miri":   [("pulse", 2, 0.025), ("bob", 1, 16), ("glow", 2, 0.03)],
    "kiki":   [("tilt", 2, 10), ("glow", 2, 0.04)],
    "talo":   [("bob", 2, 36), ("glow", 2, 0.03)],
    "luma":   [("orbit", 1, 24), ("glow", 1, 0.03)],
    "sena":   [("drift", 2, 30), ("tilt", 2, 4), ("glow", 2, 0.03)],
}


def wave(frame, cycles):
    """Whole-cycle sine: value at frame f of FRAMES; f=FRAMES wraps to f=0."""
    return math.sin(2 * math.pi * cycles * frame / FRAMES)


def render_frame(still, kinds, frame):
    dx = dy = 0.0
    angle = 0.0
    scale = 1.0
    bright = 1.0
    for kind, cycles, amp in kinds:
        w = wave(frame, cycles)
        if kind == "bob":
            dy += amp * w
        elif kind == "drift":
            dx += amp * w
        elif kind == "tilt":
            angle += amp * w
        elif kind == "pulse":
            scale += amp * w
        elif kind == "orbit":
            dx += amp * math.sin(2 * math.pi * cycles * frame / FRAMES)
            dy += amp * math.cos(2 * math.pi * cycles * frame / FRAMES)
        elif kind == "glow":
            bright += amp * w

    base = int(SIZE * MARGIN)
    s = int(base * scale)
    img = still.resize((s, s), Image.LANCZOS)
    if abs(angle) > 0.01:
        img = img.rotate(angle, resample=Image.BICUBIC, expand=False)
    if abs(bright - 1.0) > 0.002:
        img = ImageEnhance.Brightness(img).enhance(bright)

    cx = cy = s / 2
    left = cx - SIZE / 2 + dx
    top = cy - SIZE / 2 + dy
    return img.crop((int(left), int(top), int(left) + SIZE, int(top) + SIZE))


def main():
    os.makedirs(VIDEOS, exist_ok=True)
    for name, kinds in MOTION.items():
        still_path = os.path.join(STILLS, f"orbling-{name}-still-01.png")
        out_path = os.path.join(VIDEOS, f"orbling-{name}-loop-01.mp4")
        if not os.path.exists(still_path):
            print(f"[skip] {name}: missing still")
            continue
        if os.path.exists(out_path) and os.path.getsize(out_path) > 50000:
            print(f"[skip] {name}: loop exists")
            continue
        print(f"[loop] {name} ...", flush=True)
        still = Image.open(still_path).convert("RGB")
        tmp = f"/tmp/orbframes_{name}"
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        for f in range(FRAMES):
            render_frame(still, kinds, f).save(f"{tmp}/f{f:04d}.png")
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error",
            "-framerate", str(FPS), "-i", f"{tmp}/f%04d.png",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
            "-movflags", "+faststart", out_path,
        ], check=True)
        shutil.rmtree(tmp, ignore_errors=True)
        print(f"  ok -> {out_path}")
    print("DONE loops")


if __name__ == "__main__":
    main()
