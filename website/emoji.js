"use strict";
const $ = id => document.getElementById(id);
const params = new URLSearchParams(location.search);
const category = params.get("category");
const file = params.get("file");
const from = new URLSearchParams(params.get("from") || "");
const backParams = new URLSearchParams();
for (const key of ["q", "category", "format"]) {
  const value = from.get(key);
  if (value) backParams.set(key, value);
}
$("back").href = "./" + (backParams.toString() ? "?" + backParams.toString() : "");

async function init() {
  try {
    const response = await fetch("catalog.json");
    if (!response.ok) throw new Error("Catalog unavailable");
    const catalog = await response.json();
    const group = catalog.find(g => g.category === category);
    if (!group || !group.files.includes(file)) {
      $("detail-status").textContent = "Emoji not found. Return to the catalog to choose another.";
      return;
    }
    const name = file.slice(0, file.lastIndexOf("."));
    const format = file.slice(file.lastIndexOf(".") + 1).toLowerCase();
    const url = encodeURIComponent(category) + "/" + encodeURIComponent(file);
    document.title = name + " · Discord Bot Emoji Pack";
    $("emoji-title").textContent = name;
    $("detail-category").textContent = category.replaceAll("_", " ");
    $("detail-format").textContent = format.toUpperCase();
    $("download").href = url;
    $("download").download = file;

    const image = $("large-image");
    image.alt = name.replaceAll("_", " ");
    image.addEventListener("load", () => {
      $("detail-dimensions").textContent = image.naturalWidth + " × " + image.naturalHeight + " px";
    });
    image.addEventListener("error", () => {
      $("detail-dimensions").textContent = "Unavailable";
    });
    function showImage() {
      image.src = url;
      image.hidden = false;
      $("play-animation").hidden = true;
    }
    if (format === "gif" && matchMedia("(prefers-reduced-motion: reduce)").matches) {
      $("play-animation").hidden = false;
      $("play-animation").addEventListener("click", showImage, { once: true });
    } else {
      showImage();
    }
    $("detail-status").hidden = true;
    $("detail-content").hidden = false;
  } catch (error) {
    $("detail-status").textContent = "Could not load emoji details. Please refresh or return to the catalog.";
  }
}
init();
