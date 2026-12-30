"use strict";
const search = document.getElementById("credit-search");
const list = document.getElementById("credit-list");
const status = document.getElementById("credit-status");
const repo = "https://github.com/329-dev/Discord-emoji-bot-pack/blob/main/";
let entries = [];
function render() {
  const query = search.value.trim().toLowerCase();
  const matches = entries.filter(e => (e.file + " " + e.source + " " + e.kind).toLowerCase().includes(query));
  list.replaceChildren();
  const fragment = document.createDocumentFragment();
  for (const entry of matches.slice(0, 100)) {
    const item = document.createElement("li");
    item.append(entry.file + " — ");
    if (entry.kind === "review") {
      item.append("Individual source not yet recorded");
    } else {
      const link = document.createElement("a");
      link.href = entry.kind === "lucide" ? "https://lucide.dev/icons/" + encodeURIComponent(entry.source)
        : entry.kind === "project" ? repo + "artwork/" + encodeURIComponent(entry.source)
        : repo + "artwork/brands/SOURCES.md";
      link.textContent = entry.kind === "lucide" ? "Lucide: " + entry.source
        : entry.kind === "project" ? "Generator: " + entry.source : "Platform logo sources";
      item.append(link);
    }
    fragment.append(item);
  }
  list.append(fragment);
  status.textContent = "Showing " + Math.min(matches.length, 100) + " of " + matches.length + " entries. Search to narrow the list.";
}
fetch("artwork-credits.json").then(r => {
  if (!r.ok) throw new Error("Unavailable");
  return r.json();
}).then(data => {
  entries = data;
  search.addEventListener("input", render);
  render();
}).catch(() => { status.textContent = "The source index could not be loaded. See the repository credits."; });
