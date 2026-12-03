# Orblings

![Last commit](https://img.shields.io/github/last-commit/frobbmedia-creator/orblings)
![Type](https://img.shields.io/badge/type-complete%20product%20package-10b981)

**Soft-collectible glowing orb beings — the complete product package: concept → code → publishable videos.**

Orblings are tiny, luminous, personality-filled orb beings that float between dreams and the waking world. Each one is unique, emotionally expressive, and can be summoned, collected, and given short looping life via Grok Imagine.

This repository is the full, self-describing package: the concept and IP rules, the production prompts, a working code demo, and the publishing strategy — everything needed to take Orblings from idea to public drop.

> **Note (2026-08-10):** This repo is the *soft collectible* Orblings IP (glowing orb beings). It is unrelated to Frobb's *satire* series of the same name (pastel egg agents). Different voices, different assets — do not mix them.

## Package contents

| Folder / File | Purpose |
|---------------|---------|
| `docs/` | Full concept, lore, strategy, visual rules, package manifest |
| `prompts/` | Ready-to-paste Grok Imagine prompts (image + video) |
| `code/` | Working static web demo + integration notes |
| `assets/` | Placeholder + final generated media location |
| `scripts/` | Helper scripts for packaging / naming |

`docs/PACKAGE_MANIFEST.md` is the single source of truth for every file and its purpose. `docs/concept.md` holds the core vision and IP rules; `docs/strategy.md` is the publishing playbook.

## Run the demo

```bash
cd code
# Just open index.html in a browser, or:
python3 -m http.server 8080
```

Then visit http://localhost:8080

## Handoff

This package was built ship-ready for Hermes agent Max. The receiving-agent instructions are at the top of the package manifest: read the manifest and concept first, do not reinvent the IP — all visual, personality, and naming rules are locked in the docs so the brand stays consistent.

## License & ownership

All original IP concepts, prompts, and code in this repository belong to the Orblings project under the direction of the package owner.

---

A [Frobb Media](https://frobbmedia.com) project.
