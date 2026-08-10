# Orblings

**Complete Product Package — Concept → Code → Publishable Videos**

**Ship-ready for Hermes agent Max**

> **Note (2026-08-10):** This repo is the *soft collectible* Orblings IP (glowing
> orb beings). It is unrelated to Frobb's *satire* series of the same name
> (pastel egg agents, `~/FROBB_FACTORY/brands/Orblings/`). Different voices,
> different assets — do not mix them.

---

## 🚨 HANDOFF INSTRUCTIONS FOR MAX (HERMES AGENT)

**Max — start here.**

This is the full Orblings product package. Everything required to take Orblings from concept to shippable assets, code, and video content is contained in this repository.

### Quick Start for Max
1. Read this entire README first.
2. Open `docs/PACKAGE_MANIFEST.md` — it is the single source of truth for every file and its purpose.
3. Open `docs/concept.md` for the core vision and IP rules.
4. Open `prompts/imagine-video-prompts.md` and `prompts/imagine-image-prompts.md` — these are production-ready Grok Imagine prompts.
5. The working code lives in `/code`. It is a self-contained static demo + clear extension points for real Imagine integration.
6. Strategy and publishing playbook: `docs/strategy.md`.
7. When you generate new assets, place them in `/assets` and update the manifest.

**Do not reinvent the IP.** All visual, personality, and naming rules are locked in the docs. Follow them strictly so the brand stays consistent.

**Priority order for Max:**
1. Generate the launch set of 12 Orblings (images + 6s looping videos) using the provided prompts.
2. Confirm the code demo runs locally.
3. Prepare the first public drop package (see strategy.md).
4. Report back with generated asset list + any blockers.

---

## What This Package Contains

| Folder / File | Purpose |
|---------------|---------|
| `docs/` | Full concept, lore, strategy, visual rules, package manifest |
| `prompts/` | Ready-to-paste Grok Imagine prompts (image + video) |
| `code/` | Working static web demo + integration notes |
| `assets/` | Placeholder + final generated media location |
| `scripts/` | Helper scripts for packaging / naming |

---

## Core Concept (one sentence)

Orblings are tiny, luminous, personality-filled orb beings that float between dreams and the waking world. Each one is unique, emotionally expressive, and can be summoned, collected, and given short looping life via Grok Imagine.

---

## How to Run the Code Demo

```bash
cd code
# Just open index.html in a browser, or:
python3 -m http.server 8080
```

Then visit http://localhost:8080

---

## License & Ownership

This package is prepared for internal handoff and shipping.  
All original IP concepts, prompts, and code in this repository are intended for the Orblings project under the direction of the package owner.

---

**Max: You have everything you need. The package is complete and self-describing. Execute.**
