#!/usr/bin/env python3
"""Generate + mix the Orblings theme music (design priority, not an afterthought).

1. ElevenLabs Music (music_v1, instrumental) -> assets/music/orbling-[name]-theme-01.mp3
2. Mix under each loop at volume 0.25      -> assets/videos-music/orbling-[name]-loop-01.mp4
3. ffprobe-verify the audio stream exists.

Requires: ELEVENLABS_API_KEY with the music_generation permission enabled
(elevenlabs.io -> Settings -> API Keys -> Edit -> Music ON).
Resumable: skips files that already exist and verify.
"""

import json
import os
import subprocess
import sys
import time
import urllib.request

ROOT = os.path.join(os.path.dirname(__file__), "..")
MUSIC = os.path.join(ROOT, "assets", "music")
VIDSRC = os.path.join(ROOT, "assets", "videos")
VIDOUT = os.path.join(ROOT, "assets", "videos-music")

THEMES = [
    ("lumina", "Warm joyful music-box and glockenspiel melody over soft sustained strings, sunrise major key, gentle 84 BPM, tender whimsical lullaby, no drums"),
    ("ember", "Sneaky comedic pizzicato strings with bassoon, playful mischief, slow comedic timing, 96 BPM, whimsical cartoon heist feel, no drums"),
    ("nubi", "Calm felt piano lullaby over soft sea-like ambient pads, slow tide-like swells, 70 BPM, peaceful and tender, no drums"),
    ("pip", "Bouncy ukulele with handclaps and cheerful whistling, playful sparkle, 112 BPM, tiny happy cartoon energy, light percussion only"),
    ("vela", "Floating harp glissandos and celesta, blooming wonder, slow graceful rotation feel, 76 BPM, dreamy pastel orchestral, no drums"),
    ("zora", "Solo cello with sparse melancholy piano, quiet minor key, very slow gentle hover, 60 BPM, tender sadness, no drums"),
    ("solu", "Glass marimba and vibraphone tinkering melody, curious and crystalline, 88 BPM, icy sparkle, gentle wonder, no drums"),
    ("miri", "Weightless ambient strings with soft distant bells, drifting pearl calm, 66 BPM, peaceful floating, no drums"),
    ("kiki", "Tiny joyful waltz in 3/4 with musette accordion and pizzicato strings, happy little spins, 100 BPM, sweet and playful"),
    ("talo", "Small brave march with soft brass and brushed snare, steady courageous bob, 92 BPM, warm heroic tenderness"),
    ("luma", "Airy wordless choir pads with music-box melody, starlit wonder, slow orbiting shimmer, 72 BPM, celestial and gentle, no drums"),
    ("sena", "Playful kalimba groove with soft shakers, wavy gentle sway like little waves, 104 BPM, sunny tender play"),
]

LENGTH_MS = 6000


def gen_theme(name, prompt):
    key = os.environ["ELEVENLABS_API_KEY"]
    body = json.dumps({
        "prompt": prompt,
        "music_length_ms": LENGTH_MS,
        "force_instrumental": True,
        "model_id": "music_v1",
    }).encode()
    req = urllib.request.Request(
        "https://api.elevenlabs.io/v1/music",
        data=body,
        headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
    if data[:1] == b"{":
        raise RuntimeError("API returned JSON: " + data.decode()[:300])
    return data


def has_audio(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "stream=codec_type", "-of", "json", path],
        capture_output=True, text=True)
    return bool(json.loads(r.stdout or "{}").get("streams"))


def mix(name):
    src = os.path.join(VIDSRC, f"orbling-{name}-loop-01.mp4")
    bgm = os.path.join(MUSIC, f"orbling-{name}-theme-01.mp3")
    out = os.path.join(VIDOUT, f"orbling-{name}-loop-01.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", src, "-i", bgm,
        "-filter_complex", "[1:a]volume=0.25[bg];[bg]apad=whole_dur=6[a]",
        "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        "-shortest", "-movflags", "+faststart", out,
    ], check=True)
    return out


def main():
    os.makedirs(MUSIC, exist_ok=True)
    os.makedirs(VIDOUT, exist_ok=True)
    if "ELEVENLABS_API_KEY" not in os.environ:
        print("ERROR: ELEVENLABS_API_KEY not set", file=sys.stderr)
        sys.exit(1)
    failed = []
    for name, prompt in THEMES:
        mp3 = os.path.join(MUSIC, f"orbling-{name}-theme-01.mp3")
        out = os.path.join(VIDOUT, f"orbling-{name}-loop-01.mp4")
        if os.path.exists(mp3) and os.path.getsize(mp3) > 20000:
            print(f"[skip] {name} theme exists")
        else:
            print(f"[music] {name} ...", flush=True)
            try:
                data = gen_theme(name, prompt)
                with open(mp3, "wb") as f:
                    f.write(data)
                print(f"  ok {len(data)} bytes")
            except Exception as e:
                print(f"  FAILED {name}: {e}", file=sys.stderr)
                failed.append(name)
                if "music_generation" in str(e) or "401" in str(e):
                    print("Permission wall — aborting generation; fix toggle and rerun.",
                          file=sys.stderr)
                    sys.exit(2)
                time.sleep(3)
                continue
            time.sleep(1)
        if os.path.exists(mp3) and not (os.path.exists(out) and has_audio(out)):
            print(f"[mix] {name} ...", flush=True)
            mix(name)
            print(f"  ok -> {out} (audio: {has_audio(out)})")
    if failed:
        print(f"FAILED: {failed}")
        sys.exit(1)
    print("DONE music")


if __name__ == "__main__":
    main()
