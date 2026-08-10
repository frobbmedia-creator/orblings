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

// Pre-defined starter set (matches the first batch concept)
const STARTER_ORBLINGS = [
  { name: "Lumina", element: "Lumen", feeling: "Joy", motion: "gently bobs up and down", color: "#ffe8b0" },
  { name: "Ember", element: "Ember", feeling: "Mischief", motion: "tilts left and right curiously", color: "#ff9a5a" },
  { name: "Nubi", element: "Tide", feeling: "Calm", motion: "floats with a gentle side-to-side sway", color: "#7ec8e3" },
  { name: "Pip", element: "Spark", feeling: "Play", motion: "softly pulses its glow", color: "#ffe566" },
  { name: "Vela", element: "Bloom", feeling: "Wonder", motion: "slowly rotates while floating", color: "#f4b8d0" },
  { name: "Zora", element: "Shade", feeling: "Melancholy", motion: "drifts in a tiny slow orbit", color: "#8b7bb8" },
  { name: "Solu", element: "Crystal", feeling: "Curiosity", motion: "tilts left and right curiously", color: "#a8e0f0" },
  { name: "Miri", element: "Drift", feeling: "Calm", motion: "softly pulses its glow", color: "#c8cdd6" }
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
