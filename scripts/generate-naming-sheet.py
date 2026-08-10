#!/usr/bin/env python3
"""Generate a simple naming CSV for a batch of Orblings."""

import csv
from pathlib import Path

BATCH = [
    ("Lumina", "Lumen", "Joy", "gentle bob up and down"),
    ("Ember", "Ember", "Mischief", "playful left-right tilt"),
    ("Nubi", "Tide", "Calm", "slow side-to-side drift"),
    ("Pip", "Spark", "Play", "quick soft pulse + bounce"),
    ("Vela", "Bloom", "Wonder", "slow graceful rotation"),
    ("Zora", "Shade", "Melancholy", "very slow gentle hover"),
    ("Solu", "Crystal", "Curiosity", "slight curious tilt"),
    ("Miri", "Drift", "Calm", "soft floating pulse"),
    ("Kiki", "Bloom", "Joy", "happy little spins"),
    ("Talo", "Ember", "Courage", "steady strong bob"),
    ("Luma", "Lumen", "Wonder", "slow orbit of particles"),
    ("Sena", "Tide", "Play", "wavy gentle sway"),
]

def main():
    out = Path(__file__).parent.parent / "assets" / "naming-sheet.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "element", "feeling", "motion", "still_filename", "video_filename"])
        for name, element, feeling, motion in BATCH:
            still = f"orbling-{name.lower()}-still-01.png"
            video = f"orbling-{name.lower()}-loop-01.mp4"
            writer.writerow([name, element, feeling, motion, still, video])
    print(f"Wrote {out}")

if __name__ == "__main__":
    main()
