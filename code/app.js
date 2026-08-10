// Orblings interactive demo
// Simple, self-contained, ready for Max to extend with real assets.

let current = null;
let collection = JSON.parse(localStorage.getItem("orblings-collection") || "[]");

const summonBtn = document.getElementById("summonBtn");
const collectBtn = document.getElementById("collectBtn");
const card = document.getElementById("currentOrbling");
const orbVisual = document.getElementById("orbVisual");
const collectionGrid = document.getElementById("collectionGrid");

// Repo root relative to the page URL (works when served from repo root or /code/).
const REPO_BASE = location.pathname.replace(/(code\/)?index\.html$/, "");

function orbVisualHTML(orbling, mini) {
  if (orbling.image) {
    return `<img class="${mini ? "mini-orb-img" : "orb-img"}" src="${REPO_BASE}${orbling.image}" alt="${orbling.name}">`;
  }
  return `<div class="${mini ? "mini-orb" : "orb-glow"}" style="background: radial-gradient(circle at 35% 30%, #fff8e7, ${orbling.color} ${mini ? "50" : "45"}%, ${orbling.color}cc ${mini ? "" : "80%"});"></div>`;
}

function renderCurrent(orbling) {
  current = orbling;
  document.getElementById("orbName").textContent = orbling.name;
  document.getElementById("orbElement").textContent = orbling.element;
  document.getElementById("orbFeeling").textContent = orbling.feeling;
  document.getElementById("orbMotion").textContent = orbling.motion;

  orbVisual.innerHTML = "";
  if (orbling.image) {
    orbVisual.insertAdjacentHTML("beforeend", orbVisualHTML(orbling, false));
  } else {
    orbVisual.innerHTML = `
      <div class="orb-glow"></div>
      <div class="orb-face">
        <div class="eye left"></div>
        <div class="eye right"></div>
        <div class="mouth"></div>
      </div>`;
    const glow = orbVisual.querySelector(".orb-glow");
    glow.style.background = `radial-gradient(circle at 35% 30%, #fff8e7, ${orbling.color} 45%, ${orbling.color}cc 80%)`;
    glow.style.boxShadow = `0 0 40px ${orbling.color}88, inset 0 0 20px rgba(255,255,255,0.25)`;
  }

  card.classList.remove("hidden");
}

function renderCollection() {
  collectionGrid.innerHTML = "";
  collection.forEach(o => {
    const item = document.createElement("div");
    item.className = "collection-item";
    item.innerHTML = `
      ${orbVisualHTML(o, true)}
      <div class="name">${o.name}</div>
    `;
    collectionGrid.appendChild(item);
  });
}

summonBtn.addEventListener("click", () => {
  // Summon from the official first batch of 12.
  const orbling = STARTER_ORBLINGS[Math.floor(Math.random() * STARTER_ORBLINGS.length)];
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
