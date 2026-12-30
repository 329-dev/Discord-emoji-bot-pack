"use strict";
const $ = id => document.getElementById(id);
const pageSize = 60;
let icons = [], filtered = [], shown = 0;
let motionEnabled = false;
const label = s => s.replaceAll("_", " ");
const asset = (category, file) => encodeURIComponent(category) + "/" + encodeURIComponent(file);
function element(tag, className, text) {
  const el = document.createElement(tag);
  if (className) el.className = className;
  if (text !== undefined) el.textContent = text;
  return el;
}
function renderMore() {
  const fragment = document.createDocumentFragment();
  for (const icon of filtered.slice(shown, shown + pageSize)) {
    const card = element("article", "card");
    const img = element("img");
    const url = asset(icon.category, icon.file);
    if (icon.format !== "gif" || motionEnabled) img.src = url;
    img.alt = "";
    img.loading = "lazy";
    img.width = 72;
    img.height = 72;
    const link = element("a", "", "↓ Download");
    link.href = url;
    link.download = icon.file;
    link.setAttribute("aria-label", "Download " + icon.file);
    const preview = icon.format === "gif" && !motionEnabled ? element("div", "animation-placeholder", "GIF") : img;
    preview.setAttribute("aria-hidden", "true");
    card.append(preview, element("div", "name", icon.name), element("span", "tag", label(icon.category)), link);
    fragment.append(card);
  }
  $("grid").append(fragment);
  shown = Math.min(shown + pageSize, filtered.length);
  $("more").hidden = shown >= filtered.length;
  $("count").textContent = shown + " of " + filtered.length + " icons";
}
function applyFilters() {
  const query = $("search").value.trim().toLowerCase().replaceAll(" ", "_");
  const category = $("category").value, format = $("format").value;
  filtered = icons.filter(i => (!category || i.category === category) && (!format || i.format === format) &&
    (!query || (i.name + " " + i.category).toLowerCase().includes(query)));
  shown = 0;
  $("grid").replaceChildren();
  $("empty").hidden = filtered.length !== 0;
  const download = $("category-download");
  download.hidden = !category;
  if (category) download.href = "downloads/" + encodeURIComponent(category) + ".zip";
  renderMore();
}
async function init() {
  try {
    const response = await fetch("catalog.json");
    if (!response.ok) throw new Error("Catalog unavailable");
    const catalog = await response.json();
    for (const group of catalog) {
      const option = element("option", "", label(group.category) + " (" + group.files.length + ")");
      option.value = group.category;
      $("category").append(option);
      for (const file of group.files) {
        const dot = file.lastIndexOf(".");
        icons.push({category: group.category, file, name: file.slice(0, dot), format: file.slice(dot + 1).toLowerCase()});
      }
    }
    const animated = icons.filter(i => i.format === "gif").length;
    for (const value of [icons.length + " icons", catalog.length + " categories", animated + " animated"]) {
      $("stats").append(element("span", "", value));
    }
    const picks = [["moderation","ban"],["economy","balance"],["tickets","ticket"],["music","play"],["animations","loading_anim"],["general","success"]];
    for (const [category, name] of picks) {
      const icon = icons.find(i => i.category === category && i.name === name);
      if (icon && icon.format !== "gif") {
        const img = element("img");
        img.src = asset(icon.category, icon.file);
        img.alt = "";
        $("showcase").append(img);
      }
    }
    const motion = $("motion");
    motion.checked = false;
    motion.addEventListener("change", () => {
      motionEnabled = motion.checked;
      applyFilters();
    });
    $("search").addEventListener("input", applyFilters);
    $("category").addEventListener("change", applyFilters);
    $("format").addEventListener("change", applyFilters);
    $("more").addEventListener("click", renderMore);
    applyFilters();
  } catch (error) {
    $("count").textContent = "Could not load the catalog. Please refresh the page.";
  }
}
init();
