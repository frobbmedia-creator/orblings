// Seed data for the Orblings demo.
// Max: replace or extend this list with real generated Orblings later.

const ELEMENTS = ["Lumen", "Ember", "Tide", "Bloom", "Shade", "Spark", "Drift", "Crystal"];
const FEELINGS = ["Joy", "Curiosity", "Calm", "Mischief", "Wonder", "Melancholy", "Courage", "Play"];
const MOTIONS = [
  "gently bobs up and down",
  "slowly rotates while floating",
  "softly pulses its glow",
  "tilts left and right curiously",
  "drifts in a tiny slow orbit",
  "floats with a gentle side-to-side sway"
];

const NAMES = [
  "Lumina", "Ember", "Nubi", "Pip", "Vela", "Zora",
  "Solu", "Miri", "Kiki", "Talo", "Luma", "Sena",
  "Orin", "Pela", "Wisp", "Nova", "Eli", "Rumi"
];

// Pre-defined starter set — the official first batch of 12 (docs/batch checklist).
// image paths are relative to the repo root; serve the repo root (see code/README.md).
const STARTER_ORBLINGS = [
  { name: "Lumina", element: "Lumen", feeling: "Joy", motion: "gently bobs up and down", color: "#ffe8b0", image: "assets/stills/orbling-lumina-still-01.png" },
  { name: "Ember", element: "Ember", feeling: "Mischief", motion: "tilts left and right curiously", color: "#ff9a5a", image: "assets/stills/orbling-ember-still-01.png" },
  { name: "Nubi", element: "Tide", feeling: "Calm", motion: "floats with a gentle side-to-side sway", color: "#7ec8e3", image: "assets/stills/orbling-nubi-still-01.png" },
  { name: "Pip", element: "Spark", feeling: "Play", motion: "softly pulses its glow", color: "#ffe566", image: "assets/stills/orbling-pip-still-01.png" },
  { name: "Vela", element: "Bloom", feeling: "Wonder", motion: "slowly rotates while floating", color: "#f4b8d0", image: "assets/stills/orbling-vela-still-01.png" },
  { name: "Zora", element: "Shade", feeling: "Melancholy", motion: "drifts in a tiny slow orbit", color: "#8b7bb8", image: "assets/stills/orbling-zora-still-01.png" },
  { name: "Solu", element: "Crystal", feeling: "Curiosity", motion: "tilts left and right curiously", color: "#a8e0f0", image: "assets/stills/orbling-solu-still-01.png" },
  { name: "Miri", element: "Drift", feeling: "Calm", motion: "softly pulses its glow", color: "#c8cdd6", image: "assets/stills/orbling-miri-still-01.png" },
  { name: "Kiki", element: "Bloom", feeling: "Joy", motion: "happy little spins", color: "#f4b8d0", image: "assets/stills/orbling-kiki-still-01.png" },
  { name: "Talo", element: "Ember", feeling: "Courage", motion: "steady strong bob", color: "#ff9a5a", image: "assets/stills/orbling-talo-still-01.png" },
  { name: "Luma", element: "Lumen", feeling: "Wonder", motion: "slow orbit of particles", color: "#ffe8b0", image: "assets/stills/orbling-luma-still-01.png" },
  { name: "Sena", element: "Tide", feeling: "Play", motion: "wavy gentle sway", color: "#7ec8e3", image: "assets/stills/orbling-sena-still-01.png" }
];

function randomFrom(arr) {
  return arr[Math.floor(Math.random() * arr.length)];
}

function createRandomOrbling() {
  return {
    name: randomFrom(NAMES),
    element: randomFrom(ELEMENTS),
    feeling: randomFrom(FEELINGS),
    motion: randomFrom(MOTIONS),
    color: `hsl(${Math.floor(Math.random() * 360)}, 70%, 70%)`
  };
}
