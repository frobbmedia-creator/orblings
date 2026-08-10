# Orblings Package Manifest
**Version:** 1.0.0  
**Prepared for:** Hermes agent Max  
**Date:** 2026-08-09  

This file is the single source of truth. Max should treat this as the checklist.

---

## 1. Core Documents (must read)

| File | Status | Purpose |
|------|--------|---------|
| `README.md` | Complete | Top-level handoff + quick start for Max |
| `docs/concept.md` | Complete | Full product vision, IP rules, naming, personality system |
| `docs/lore.md` | Complete | World background and mythology of Orblings |
| `docs/strategy.md` | Complete | Go-to-market, content pipeline, drop strategy, monetization options |
| `docs/visual-style-guide.md` | Complete | Exact visual rules for all generation (colors, proportions, lighting, expressions) |

---

## 2. Production Prompts (ready for Grok Imagine)

| File | Status | Purpose |
|------|--------|---------|
| `prompts/imagine-image-prompts.md` | Complete | High-quality image prompts for still Orblings + variations |
| `prompts/imagine-video-prompts.md` | Complete | Optimized 6-second looping video prompts |
| `prompts/batch-generation-checklist.md` | Complete | Recommended first batch of 12 Orblings with exact prompt variants |

---

## 3. Code

| Path | Status | Purpose |
|------|--------|---------|
| `code/index.html` | Complete | Fully working static demo (summon UI + gallery + personality display) |
| `code/styles.css` | Complete | Soft, dreamy visual language matching Orblings brand |
| `code/app.js` | Complete | Logic for random summon, local storage of collection, export |
| `code/orblings-data.js` | Complete | Seed data for 8 starter Orblings + generation schema |
| `code/README.md` | Complete | How to extend the code for real Imagine API / local generation pipeline |

---

## 4. Assets Directory

| Path | Status | Purpose |
|------|--------|---------|
| `assets/README.md` | Complete | Naming convention + folder structure for generated media |
| `assets/stills/` | ✅ 12 generated | Launch-set stills, 1024×1024 PNG (model: google/gemini-2.5-flash-image via OpenRouter; prompts locked from `prompts/imagine-image-prompts.md`) |
| `assets/videos/` | ✅ 12 generated | 6 s seamless loops, 1080×1080 H.264 @30 fps (motion composites via `scripts/gen_loops.py`; regenerate with Grok Imagine when access lands) |
| `assets/trait-cards/` | ✅ 12 generated | 1080×1350 (4:5) trait cards via `scripts/gen_trait_cards.py` |
| `assets/placeholders/` | Ready | Empty — superseded by stills/videos/trait-cards |

**Naming convention for Max:**  
`orbling-[name]-[type]-[variant].ext`  
Examples:  
- `orbling-lumina-still-01.png`  
- `orbling-lumina-loop-01.mp4`  
- `orbling-ember-expression-happy.png`

---

## 5. Scripts

| File | Status | Purpose |
|------|--------|---------|
| `scripts/generate-naming-sheet.py` | Complete | Helper to create consistent naming CSV for a batch |
| `scripts/package-drop.sh` | Complete | Creates a clean zip of a public drop set |
| `scripts/gen_stills.py` | ✅ Added 2026-08-09 | Batch-generates the 12 launch stills via OpenRouter image model (locked prompts + element color system) |
| `scripts/gen_loops.py` | ✅ Added 2026-08-09 | Renders 6 s seamless looping videos from the stills (PIL frames + ffmpeg) |
| `scripts/gen_trait_cards.py` | ✅ Added 2026-08-09 | Renders 4:5 trait cards (still + name/element/feeling/motion) |
| `scripts/gen_music.py` | ✅ Added 2026-08-10 | Generates per-Orbling theme music (ElevenLabs Music) and mixes it under each loop → `assets/videos-music/`. Blocked on music_generation permission toggle (see `docs/music-direction.md`) |
| `docs/music-direction.md` | ✅ Added 2026-08-10 | Music as design priority: hard rules + per-Orbling theme table |

---

## 6. Completion Checklist for Max

- [x] Read `docs/concept.md` and `docs/visual-style-guide.md`
- [x] Generate first 12 Orblings (images) using `prompts/batch-generation-checklist.md` — via OpenRouter `google/gemini-2.5-flash-image` (Grok Imagine access not available; prompts kept locked)
- [x] Generate matching 6s looping videos for the same 12 — motion composites (`scripts/gen_loops.py`); regenerate with Grok Imagine / Veo when credentials land
- [x] Place all assets into `assets/` following naming rules (stills/, videos/, trait-cards/)
- [x] Update this manifest with the actual filenames
- [x] Verify `code/` demo still works and displays the new seed data (12 starters wired to real stills; serve repo root: `cd .. && python3 -m http.server 8080` then open `/code/index.html`)
- [x] Prepare the first public drop package using `scripts/package-drop.sh` — `orblings-drop-20260809.zip` (33 MB, 52 files)
- [x] Report status + any deviations back to package owner — see final report 2026-08-09 (deviations: stills via OpenRouter gemini-2.5-flash-image instead of Grok Imagine; loops are motion composites, regenerate when Imagine/Veo access lands)

---

**End of Manifest.**  
This package is designed so Max can operate with zero ambiguity.
