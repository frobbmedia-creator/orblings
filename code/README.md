# Orblings Code Demo

This is a lightweight, dependency-free interactive demo.

## Run it

Serve from the **repo root** so the generated stills resolve:
```bash
cd ..            # repo root
python3 -m http.server 8080
```
Open http://localhost:8080/code/index.html

(Serving from inside `code/` also works — the app derives the repo root from the URL.)

## What it does
- Summons a random Orbling from the official first batch of 12
- Shows the real generated still plus name, element, feeling, and signature motion
- Lets the user collect them (saved in localStorage)
- Soft visual language that matches the brand

## Extension status (2026-08-09)
1. ✅ Placeholder orb replaced with real generated stills (`assets/stills/`).
2. ✅ `orblings-data.js` expanded to the final 12 from the batch checklist.
3. Loops live in `assets/videos/` — a player can be added later.
4. ✅ Trait cards rendered as PNG via `scripts/gen_trait_cards.py`.

The code is intentionally minimal so it can be handed off cleanly or embedded anywhere.
