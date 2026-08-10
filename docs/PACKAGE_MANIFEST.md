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
| `assets/placeholders/` | Ready | Empty — Max populates with generated images/videos |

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

---

## 6. Completion Checklist for Max

- [ ] Read `docs/concept.md` and `docs/visual-style-guide.md`
- [ ] Generate first 12 Orblings (images) using `prompts/batch-generation-checklist.md`
- [ ] Generate matching 6s looping videos for the same 12
- [ ] Place all assets into `assets/` following naming rules
- [ ] Update this manifest with the actual filenames
- [ ] Verify `code/` demo still works and displays the new seed data if desired
- [ ] Prepare the first public drop package using `scripts/package-drop.sh`
- [ ] Report status + any deviations back to package owner

---

**End of Manifest.**  
This package is designed so Max can operate with zero ambiguity.
