# Orblings — Music Direction

**Status: design priority, not an afterthought (Frank's directive 2026-08-10).**
Every Orbling ships as a *pair*: visual + its own theme music. The track is chosen
to drive the character's element and feeling — never generic, never digital noise.

## Hard rules
1. REAL music only. No random/computer noise beds (Grok failed this; banned).
2. No stock-library scraping (Frank blocked). Generated bespoke per Orbling via
   ElevenLabs Music (`music_v1`, instrumental) — or Lyria 3 when the Google key is revived.
3. Every loop video ships WITH its theme mixed under the visual (~-12 dB / volume 0.25).
4. Music must match the element/feeling table below. Off-theme track = out of brand,
   same as a wrong-colored orb.

## Per-Orbling theme direction (drives the prompts in scripts/gen_music.py)

| Name   | Element | Feeling    | Theme music direction |
|--------|---------|------------|------------------------|
| Lumina | Lumen   | Joy        | music box + glockenspiel over warm strings, sunrise major, 84 BPM |
| Ember  | Ember   | Mischief   | sneaky pizzicato strings + bassoon, comedic timing, 96 BPM |
| Nubi   | Tide    | Calm       | felt piano + soft sea-like pads, lullaby, 70 BPM |
| Pip    | Spark   | Play       | ukulele + handclaps + whistle, bouncy, 112 BPM |
| Vela   | Bloom   | Wonder     | harp glissandos + celesta, floating wonder, 76 BPM |
| Zora   | Shade   | Melancholy | solo cello + sparse piano, minor key, 60 BPM |
| Solu   | Crystal | Curiosity  | glass marimba + vibraphone, tinkering curiosity, 88 BPM |
| Miri   | Drift   | Calm       | ambient strings + soft bells, weightless, 66 BPM |
| Kiki   | Bloom   | Joy        | little waltz: musette accordion + pizzicato, 3/4, 100 BPM |
| Talo   | Ember   | Courage    | tiny brave march: soft brass + brushed snare, 92 BPM |
| Luma   | Lumen   | Wonder     | airy choir pads + music box, starlit, 72 BPM |
| Sena   | Tide    | Play       | kalimba + soft shakers, wavy playful groove, 104 BPM |

## Pipeline (scripts/gen_music.py)
1. Generate `assets/music/orbling-[name]-theme-01.mp3` (6 s, instrumental).
2. Mix under the loop: `assets/videos-music/orbling-[name]-loop-01.mp4`
   (BGM volume 0.25, AAC, -shortest, +faststart).
3. ffprobe-verify the audio stream exists before calling anything shippable.
4. The drop package and social posts use the videos-music/ versions.

## Current blocker (2026-08-10)
ElevenLabs key is valid (voices 200) but lacks the `music_generation` permission
(401 missing_permissions). One-time fix: elevenlabs.io → Settings → API Keys →
Edit → toggle Music ON. Google Lyria backup is down too (vault GOOGLE_AI_API_KEY
invalid). Until then, visuals ship; music joins the instant the toggle flips.
