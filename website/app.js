"use strict";
const $ = id => document.getElementById(id);
const pageSize = 60;
const mobilePanel = matchMedia("(max-width: 900px)");
let icons = [], filtered = [], shown = 0, selectedCategory = "", motionEnabled = false;
let categories = [];
const label = value => value.replaceAll("_", " ");
const asset = (category, file) => encodeURIComponent(category) + "/" + encodeURIComponent(file);
function element(tag, className = "", text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}
function catalogState() {
  const state = new URLSearchParams();
  if ($("search").value) state.set("q", $("search").value);
  if (selectedCategory) state.set("category", selectedCategory);
  if ($("format").value) state.set("format", $("format").value);
  return state;
}
function setPanel(open) {
  document.querySelector(".category-sidebar").classList.toggle("is-open", open);
  $("category-toggle").setAttribute("aria-expanded", String(open));
  if (open) requestAnimationFrame(revealSelectedCategory);
}
function revealSelectedCategory() {
  const list = $("category-list");
  const selected = list.querySelector('[aria-selected="true"]');
  if (!selected || selected.hidden || !list.clientHeight) return;
  const item = selected.getBoundingClientRect();
  const bounds = list.getBoundingClientRect();
  if (item.top < bounds.top || item.bottom > bounds.bottom) {
    list.scrollTop += item.top - bounds.top - 4;
  }
}
function updateCategoryOptions() {
  const options = [...$("category-list").querySelectorAll("[role=option]")];
  const visible = options.filter(option => !option.hidden);
  for (const option of options) {
    const active = option.dataset.category === selectedCategory;
    option.setAttribute("aria-selected", String(active));
    option.tabIndex = -1;
  }
  const focusable = visible.find(option => option.dataset.category === selectedCategory) || visible[0];
  if (focusable) focusable.tabIndex = 0;
  $("category-empty").hidden = visible.length !== 0;
  $("category-toggle-label").textContent = "Categories · " + (selectedCategory ? label(selectedCategory) : "All");
}
function chooseCategory(category) {
  selectedCategory = category;
  updateCategoryOptions();
  applyFilters();
  if (mobilePanel.matches) {
    setPanel(false);
    $("category-toggle").focus();
  }
}
function renderCategories() {
  const list = $("category-list");
  list.replaceChildren();
  for (const group of [{category:"", files:icons}, ...categories]) {
    const button = element("button", "category-option");
    button.type = "button";
    button.setAttribute("role", "option");
    button.dataset.category = group.category;
    const badge = UIIcons.category(group.category || "grid");
    const text = element("span", "category-name", group.category ? label(group.category) : "All categories");
    const count = element("span", "category-count", String(group.files.length));
    const check = element("span", "category-check");
    check.append(UIIcons.icon("check"));
    button.append(badge, text, count, check);
    button.addEventListener("click", () => chooseCategory(group.category));
    list.append(button);
  }
  updateCategoryOptions();
}
function filterCategories() {
  const query = $("category-search").value.trim().toLowerCase().replaceAll("_", " ");
  for (const option of $("category-list").querySelectorAll("[role=option]")) {
    const name = option.dataset.category ? label(option.dataset.category) : "All categories";
    option.hidden = !name.toLowerCase().includes(query);
  }
  updateCategoryOptions();
}
function renderMore() {
  const fragment = document.createDocumentFragment();
  for (const icon of filtered.slice(shown, shown + pageSize)) {
    const card = element("article", "card");
    const url = asset(icon.category, icon.file);
    const view = element("a", "card-view");
    const detailParams = new URLSearchParams({category:icon.category, file:icon.file});
    const state = catalogState().toString();
    if (state) detailParams.set("from", state);
    view.href = "emoji.html?" + detailParams.toString();
    view.setAttribute("aria-label", "View " + icon.name + " in " + label(icon.category));
    const art = element("span", "card-art");
    art.setAttribute("aria-hidden", "true");
    if (icon.format === "gif" && !motionEnabled) {
      const placeholder = element("span", "gif-placeholder");
      placeholder.append(UIIcons.icon("film"), element("span", "", "GIF"));
      art.append(placeholder);
    } else {
      const img = element("img");
      img.src = url;
      img.alt = "";
      img.loading = "lazy";
      img.width = 80;
      img.height = 80;
      art.append(img);
    }
    view.append(art, element("span", "name", icon.name));
    const footer = element("div", "card-footer");
    const tag = element("span", "tag", label(icon.category));
    tag.style.setProperty("--category-color", UIIcons.color(icon.category));
    const download = element("a", "card-download");
    download.href = url;
    download.download = icon.file;
    download.setAttribute("aria-label", "Download " + icon.file);
    download.title = "Download " + icon.file;
    download.append(UIIcons.icon("download"));
    footer.append(tag, download);
    card.append(view, footer);
    fragment.append(card);
  }
  $("grid").append(fragment);
  shown = Math.min(shown + pageSize, filtered.length);
  $("more").hidden = shown >= filtered.length;
  $("count").textContent = "Showing " + shown.toLocaleString("en") + " of " + filtered.length.toLocaleString("en") + " emojis";
}
function applyFilters() {
  const url = new URL(location.href);
  for (const key of ["q", "category", "format"]) url.searchParams.delete(key);
  for (const [key, value] of catalogState()) url.searchParams.set(key, value);
  history.replaceState(null, "", url);
  const query = $("search").value.trim().toLowerCase().replaceAll(" ", "_");
  const format = $("format").value;
  filtered = icons.filter(icon => (!selectedCategory || icon.category === selectedCategory) &&
    (!format || icon.format === format) &&
    (!query || (icon.name + " " + icon.category).toLowerCase().includes(query)));
  shown = 0;
  $("grid").replaceChildren();
  $("empty").hidden = filtered.length !== 0;
  $("category-download").hidden = !selectedCategory;
  if (selectedCategory) $("category-download").href = "downloads/" + encodeURIComponent(selectedCategory) + ".zip";
  renderMore();
}
function renderHero(animated) {
  for (const [value, name] of [[icons.length, "Emojis"], [categories.length, "Categories"], [animated, "Animated GIFs"]]) {
    const stat = element("div", "stat");
    stat.append(element("strong", "", value.toLocaleString("en")), element("span", "", name));
    $("stats").append(stat);
  }
  const picks = [["moderation","ban"],["economy","balance"],["tickets","ticket"],["music","play"],["magic_runes","fire"]];
  picks.forEach(([category, name], index) => {
    const icon = icons.find(item => item.category === category && item.name === name && item.format === "png");
    if (!icon) return;
    const tile = element("div", "hero-tile tile-" + index);
    const img = element("img");
    img.src = asset(icon.category, icon.file);
    img.alt = "";
    img.width = 72;
    img.height = 72;
    tile.append(img);
    $("showcase").append(tile);
  });
}
async function init() {
  try {
    const response = await fetch("catalog.json");
    if (!response.ok) throw new Error("Catalog unavailable");
    categories = await response.json();
    for (const group of categories) {
      for (const file of group.files) {
        const dot = file.lastIndexOf(".");
        icons.push({category:group.category, file, name:file.slice(0, dot), format:file.slice(dot + 1).toLowerCase()});
      }
    }
    const initial = new URLSearchParams(location.search);
    $("search").value = initial.get("q") || "";
    const category = initial.get("category") || "";
    if (categories.some(group => group.category === category)) selectedCategory = category;
    if (["png", "gif"].includes(initial.get("format"))) $("format").value = initial.get("format");
    renderHero(icons.filter(icon => icon.format === "gif").length);
    renderCategories();
    if (!mobilePanel.matches) requestAnimationFrame(revealSelectedCategory);
    $("category-toggle").addEventListener("click", () => {
      setPanel($("category-toggle").getAttribute("aria-expanded") !== "true");
    });
    document.querySelector(".category-sidebar").addEventListener("keydown", event => {
      if (event.key === "Escape" && mobilePanel.matches) {
        setPanel(false);
        $("category-toggle").focus();
      }
    });
    $("category-list").addEventListener("keydown", event => {
      if (!["ArrowDown", "ArrowUp", "Home", "End"].includes(event.key)) return;
      const options = [...$("category-list").querySelectorAll("[role=option]")].filter(option => !option.hidden);
      if (!options.length) return;
      event.preventDefault();
      const index = options.indexOf(document.activeElement);
      const next = event.key === "Home" ? 0 : event.key === "End" ? options.length - 1
        : (index + (event.key === "ArrowDown" ? 1 : -1) + options.length) % options.length;
      for (const option of options) option.tabIndex = -1;
      options[next].tabIndex = 0;
      options[next].focus();
    });
    $("category-search").addEventListener("input", filterCategories);
    $("search").addEventListener("input", applyFilters);
    $("format").addEventListener("change", applyFilters);
    $("motion").checked = false;
    $("motion").addEventListener("change", () => {
      motionEnabled = $("motion").checked;
      applyFilters();
    });
    $("more").addEventListener("click", renderMore);
    applyFilters();
  } catch (error) {
    $("count").textContent = "Could not load the catalog. Please refresh the page.";
  }
}
init();

