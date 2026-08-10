// Orblings interactive demo
// Simple, self-contained, ready for Max to extend with real assets.

let current = null;
let collection = JSON.parse(localStorage.getItem("orblings-collection") || "[]");

const summonBtn = document.getElementById("summonBtn");
const collectBtn = document.getElementById("collectBtn");
const card = document.getElementById("currentOrbling");
const orbVisual = document.getElementById("orbVisual");
const collectionGrid = document.getElementById("collectionGrid");

function renderCurrent(orbling) {
  current = orbling;
  document.getElementById("orbName").textContent = orbling.name;
  document.getElementById("orbElement").textContent = orbling.element;
  document.getElementById("orbFeeling").textContent = orbling.feeling;
  document.getElementById("orbMotion").textContent = orbling.motion;

  const glow = orbVisual.querySelector(".orb-glow");
  glow.style.background = `radial-gradient(circle at 35% 30%, #fff8e7, ${orbling.color} 45%, ${orbling.color}cc 80%)`;
  glow.style.boxShadow = `0 0 40px ${orbling.color}88, inset 0 0 20px rgba(255,255,255,0.25)`;

  card.classList.remove("hidden");
}

function renderCollection() {
  collectionGrid.innerHTML = "";
  collection.forEach(o => {
    const item = document.createElement("div");
    item.className = "collection-item";
    item.innerHTML = `
      <div class="mini-orb" style="background: radial-gradient(circle at 35% 30%, #fff8e7, ${o.color} 50%, ${o.color}cc);"></div>
      <div class="name">${o.name}</div>
    `;
    collectionGrid.appendChild(item);
  });
}

summonBtn.addEventListener("click", () => {
  // 60% chance of a starter, 40% fully random for variety
  const orbling = Math.random() < 0.6
    ? STARTER_ORBLINGS[Math.floor(Math.random() * STARTER_ORBLINGS.length)]
    : createRandomOrbling();
  renderCurrent(orbling);
});

collectBtn.addEventListener("click", () => {
  if (!current) return;
  const already = collection.some(o => o.name === current.name && o.element === current.element);
  if (!already) {
    collection.push({ ...current });
    localStorage.setItem("orblings-collection", JSON.stringify(collection));
    renderCollection();
  }
  collectBtn.textContent = "Collected ✓";
  setTimeout(() => {
    collectBtn.textContent = "Collect";
  }, 1200);
});

// Init
renderCollection();
