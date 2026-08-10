#!/usr/bin/env python3
"""Generate the 12 launch-set Orbling stills via OpenRouter image model,
using the locked prompts from prompts/imagine-image-prompts.md and the
element color system from docs/visual-style-guide.md."""

import base64
import json
import os
import sys
import time
import urllib.request

API = "https://openrouter.ai/api/v1/chat/completions"
MODEL = os.environ.get("ORBLING_MODEL", "google/gemini-2.5-flash-image")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "assets", "stills")

BATCH = [
    ("Lumina", "Lumen",   "Joy",        "gentle bob up and down"),
    ("Ember",  "Ember",   "Mischief",   "playful left-right tilt"),
    ("Nubi",   "Tide",    "Calm",       "slow side-to-side drift"),
    ("Pip",    "Spark",   "Play",       "quick soft pulse + bounce"),
    ("Vela",   "Bloom",   "Wonder",     "slow graceful rotation"),
    ("Zora",   "Shade",   "Melancholy", "very slow gentle hover"),
    ("Solu",   "Crystal", "Curiosity",  "slight curious tilt"),
    ("Miri",   "Drift",   "Calm",       "soft floating pulse"),
    ("Kiki",   "Bloom",   "Joy",        "happy little spins"),
    ("Talo",   "Ember",   "Courage",    "steady strong bob"),
    ("Luma",   "Lumen",   "Wonder",     "slow orbit of particles"),
    ("Sena",   "Tide",    "Play",       "wavy gentle sway"),
]

ELEMENT_LOOK = {
    "Lumen":   "Soft warm white-gold internal glow with gentle golden particles inside",
    "Ember":   "Soft warm orange-to-deep-red internal glow with subtle ember sparks",
    "Tide":    "Soft aqua-to-blue internal glow with gentle flowing color swirls",
    "Bloom":   "Soft pink-lavender internal glow with delicate petal-like light swirls",
    "Shade":   "Deep indigo-violet internal glow, dimmer and quieter, with faint violet swirls",
    "Spark":   "Bright yellow-cyan internal glow with tiny electric white sparks",
    "Drift":   "Soft silver-pearl internal glow with muted gray-blue swirls",
    "Crystal": "Icy translucent blue internal glow with faint rainbow refraction at the edges",
}

ELEMENT_BG = {
    "Lumen":   "clean soft cream-to-pale-gold gradient background",
    "Ember":   "clean soft warm amber gradient background",
    "Tide":    "clean soft blue-green gradient background",
    "Bloom":   "clean soft lilac-to-petal-peach gradient background",
    "Shade":   "clean soft deep indigo-to-violet gradient background",
    "Spark":   "clean soft pale yellow-to-cyan gradient background",
    "Drift":   "clean soft pearl-silver-to-gray-blue gradient background",
    "Crystal": "clean soft icy-blue gradient background",
}

FEELING_FACE = {
    "Joy":        "large bright eyes and a tiny happy curved mouth",
    "Mischief":   "large expressive eyes and a tiny mischievous smile",
    "Calm":       "large soft eyes and a tiny peaceful mouth",
    "Play":       "large sparkling playful eyes and a tiny cheerful smile",
    "Wonder":     "large wide curious eyes with tiny star highlights and a tiny 'o' mouth",
    "Melancholy": "large soft slightly droopy gentle eyes and a tiny quiet mouth, dimmer glow",
    "Curiosity":  "large wide tilted curious eyes and a tiny 'o' mouth",
    "Courage":    "large steady bright determined eyes and a tiny confident smile",
}


def prompt_for(name, element, feeling, motion):
    return (
        f"A single adorable Orbling named {name}: a perfect soft glowing orb creature, "
        f"{element} element, {feeling} feeling. "
        f"Simple cute face with {FEELING_FACE[feeling]}. "
        f"{ELEMENT_LOOK[element]}. "
        f"Centered composition, soft dreamy lighting coming from inside the orb, gentle bloom, "
        f"{ELEMENT_BG[element]}, high detail, whimsical, "
        f"tender, protective feeling, no limbs, no clothing, no text, no harsh shadows."
    )


def generate(prompt, tries=3):
    key = os.environ["OPENROUTER_API_KEY"]
    body = json.dumps({
        "model": MODEL,
        "modalities": ["image", "text"],
        "messages": [{"role": "user", "content": prompt}],
    }).encode()
    for attempt in range(tries):
        req = urllib.request.Request(
            API, data=body,
            headers={"Authorization": f"Bearer {key}",
                     "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                d = json.load(r)
            msg = d["choices"][0]["message"]
            imgs = msg.get("images") or []
            if not imgs:
                raise RuntimeError("no image in response: " + json.dumps(d)[:200])
            url = imgs[0]["image_url"]["url"]
            if url.startswith("data:"):
                return base64.b64decode(url.split(",", 1)[1])
            raise RuntimeError("unexpected url " + url[:80])
        except Exception as e:
            print(f"  attempt {attempt+1} failed: {e}", file=sys.stderr)
            time.sleep(4 * (attempt + 1))
    return None


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    log = []
    for name, element, feeling, motion in BATCH:
        out = os.path.join(OUT_DIR, f"orbling-{name.lower()}-still-01.png")
        if os.path.exists(out) and os.path.getsize(out) > 50000:
            print(f"[skip] {name} already exists")
            log.append({"name": name, "file": os.path.basename(out), "status": "skipped"})
            continue
        print(f"[gen] {name} ({element}/{feeling}) ...", flush=True)
        data = generate(prompt_for(name, element, feeling, motion))
        if data:
            with open(out, "wb") as f:
                f.write(data)
            print(f"  ok {len(data)} bytes -> {out}")
            log.append({"name": name, "file": os.path.basename(out), "status": "ok",
                        "bytes": len(data), "model": MODEL})
        else:
            print(f"  FAILED {name}")
            log.append({"name": name, "status": "failed"})
        time.sleep(1)
    with open(os.path.join(OUT_DIR, "generation-log.json"), "w") as f:
        json.dump(log, f, indent=2)
    oks = sum(1 for l in log if l["status"] in ("ok", "skipped"))
    print(f"DONE {oks}/{len(BATCH)} stills")


if __name__ == "__main__":
    main()
