# Orblings Code Demo

This is a lightweight, dependency-free interactive demo.

## Run it
```bash
cd code
python3 -m http.server 8080
```
Open http://localhost:8080

## What it does
- Summons a random Orbling (mix of curated starters + generated)
- Shows name, element, feeling, and signature motion
- Lets the user collect them (saved in localStorage)
- Soft visual language that matches the brand

## How Max should extend it
1. Replace the placeholder orb with real generated stills (use `<img>` tags).
2. Add a video player for the 6-second loops when available.
3. Expand `orblings-data.js` with the final 12 from the batch checklist.
4. Optional: add a simple “trait card” export as PNG later.

The code is intentionally minimal so it can be handed off cleanly or embedded anywhere.
