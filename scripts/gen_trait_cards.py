#!/usr/bin/env python3
"""Render 4:5 trait cards for the 12 launch Orblings.
Top: the generated still. Bottom: name + element / feeling / motion on a
soft gradient card (text lives on the separate card, never burned into
the primary still/video)."""

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
STILLS = os.path.join(ROOT, "assets", "stills")
CARDS = os.path.join(ROOT, "assets", "trait-cards")

W, H = 1080, 1350
IMG_H = 900

BATCH = [
    ("Lumina", "Lumen", "Joy", "gentle bob up and down", (255, 232, 176)),
    ("Ember", "Ember", "Mischief", "playful left-right tilt", (255, 154, 90)),
    ("Nubi", "Tide", "Calm", "slow side-to-side drift", (126, 200, 227)),
    ("Pip", "Spark", "Play", "quick soft pulse + bounce", (255, 229, 102)),
    ("Vela", "Bloom", "Wonder", "slow graceful rotation", (244, 184, 208)),
    ("Zora", "Shade", "Melancholy", "very slow gentle hover", (139, 123, 184)),
    ("Solu", "Crystal", "Curiosity", "slight curious tilt", (168, 224, 240)),
    ("Miri", "Drift", "Calm", "soft floating pulse", (200, 205, 214)),
    ("Kiki", "Bloom", "Joy", "happy little spins", (244, 184, 208)),
    ("Talo", "Ember", "Courage", "steady strong bob", (255, 154, 90)),
    ("Luma", "Lumen", "Wonder", "slow orbit of particles", (255, 232, 176)),
    ("Sena", "Tide", "Play", "wavy gentle sway", (126, 200, 227)),
]

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf",
    "/System/Library/Fonts/Supplemental/Trebuchet Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/Library/Fonts/Arial.ttf",
]


def font(size, bold=False):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def main():
    os.makedirs(CARDS, exist_ok=True)
    for name, element, feeling, motion, rgb in BATCH:
        out = os.path.join(CARDS, f"orbling-{name.lower()}-traitcard.png")
        if os.path.exists(out):
            print(f"[skip] {name}")
            continue
        card = Image.new("RGB", (W, H), (16, 14, 26))
        d = ImageDraw.Draw(card)

        # soft gradient band behind text area
        for y in range(IMG_H, H):
            t = (y - IMG_H) / (H - IMG_H)
            r = int(16 + (rgb[0] * 0.18) * t)
            g = int(14 + (rgb[1] * 0.18) * t)
            b = int(26 + (rgb[2] * 0.18) * t)
            d.line([(0, y), (W, y)], fill=(r, g, b))

        still = Image.open(os.path.join(STILLS, f"orbling-{name.lower()}-still-01.png")).convert("RGB")
        still = still.resize((W, IMG_H), Image.LANCZOS)
        card.paste(still, (0, 0))

        f_name = font(96)
        f_trait = font(46)
        f_motion = font(42)

        d.text((W // 2, IMG_H + 90), name, font=f_name, fill=(255, 250, 240), anchor="mm")
        d.text((W // 2, IMG_H + 190), f"{element}  •  {feeling}", font=f_trait,
               fill=tuple(min(255, c + 90) for c in rgb), anchor="mm")
        d.text((W // 2, IMG_H + 280), f"signature motion: {motion}", font=f_motion,
               fill=(210, 205, 220), anchor="mm")

        card.save(out)
        print(f"[card] {name} -> {out}")
    print("DONE trait cards")


if __name__ == "__main__":
    main()
