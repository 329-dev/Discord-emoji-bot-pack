"use strict";
(() => {
  const paths = {
    camera: '<rect x="3" y="7" width="18" height="14" rx="3"/><path d="m8 7 2-4h4l2 4"/><circle cx="12" cy="14" r="4"/>',
    castle: '<path d="M3 21V8h3V4h3v4h6V4h3v4h3v13H3Zm6 0v-5a3 3 0 0 1 6 0v5"/>',
    car: '<path d="m3 13 3-6h12l3 6v5H3v-5Zm0 0h18M6 18v3m12-3v3"/><path d="M6 15h2m8 0h2"/>',
    flask: '<path d="M9 3h6m-5 0v7L4 20h16l-6-10V3M7 16h10"/>',
    chip: '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9" y="9" width="6" height="6" rx="1"/><path d="M9 3v3m6-3v3M9 18v3m6-3v3M3 9h3m-3 6h3m12-6h3m-3 6h3"/>',
    building: '<path d="M4 21V8l8-5 8 5v13H4Zm5 0v-5h6v5M8 10h2m4 0h2"/>',
    utensils: '<path d="M4 3v6a3 3 0 0 0 6 0V3M7 3v18m13 0V3c-4 3-5 7-5 11h5"/>',
    card: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="m12 7 4 5-4 5-4-5 4-5Z"/>',
    search: '<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
    layers: '<path d="m12 3 9 5-9 5-9-5 9-5Zm-9 9 9 5 9-5M3 16l9 5 9-5"/>',
    external: '<path d="M13 5h6v6m0-6-9 9"/><path d="M19 14v5H5V5h5"/>',
    download: '<path d="M12 3v12m-5-5 5 5 5-5M4 17v4h16v-4"/>',
    "arrow-down": '<path d="M12 4v15m-6-6 6 6 6-6"/>',
    "chevron-down": '<path d="m6 9 6 6 6-6"/>',
    check: '<path d="m5 12 4 4L19 6"/>',
    grid: '<rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/>',
    shield: '<path d="M12 3 20 6v6c0 5-4 8-8 10-4-2-8-5-8-10V6l8-3Z"/><path d="m8 12 3 3 5-6"/>',
    coin: '<circle cx="12" cy="12" r="9"/><path d="M12 6v12m3-9c-1-2-6-2-6 1 0 3 6 1 6 4 0 3-5 3-6 1"/>',
    game: '<path d="M8 7h8c3 0 5 5 5 9s-3 5-6 1H9c-3 4-6 3-6-1s2-9 5-9Z"/><path d="M8 10v6m-3-3h6m5-1h.1m3 3h.1"/>',
    code: '<path d="m8 7-5 5 5 5m8-10 5 5-5 5m-3-13-2 16"/>',
    spark: '<path d="m12 2 2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5L12 2Z"/>',
    music: '<path d="M9 18V6l11-3v12M9 9l11-3"/><ellipse cx="6" cy="18" rx="3" ry="2"/><ellipse cx="17" cy="15" rx="3" ry="2"/>',
    paw: '<ellipse cx="12" cy="16" rx="6" ry="4"/><ellipse cx="5" cy="10" rx="2" ry="3"/><ellipse cx="10" cy="6" rx="2" ry="3"/><ellipse cx="15" cy="6" rx="2" ry="3"/><ellipse cx="20" cy="10" rx="2" ry="3"/>',
    heart: '<path d="M12 21 4 13C-1 7 7 2 12 8c5-6 13-1 8 5l-8 8Z"/>',
    ticket: '<path d="M3 8V5h18v5a2 2 0 0 0 0 4v5H3v-5a2 2 0 0 0 0-4V8Z"/><path d="M15 7v2m0 3v2m0 3v1"/>',
    box: '<path d="m12 3 9 5v9l-9 5-9-5V8l9-5Zm0 10 9-5m-9 5L3 8m9 5v9M7 5l10 6"/>',
    map: '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3V6Zm6-3v15m6-12v15"/>',
    weather: '<path d="M7 18h11a4 4 0 1 0-1-8 6 6 0 0 0-11 3 3 3 0 0 0 1 5Z"/>',
    user: '<circle cx="12" cy="7" r="4"/><path d="M4 21c0-5 3-8 8-8s8 3 8 8"/>',
    clock: '<circle cx="12" cy="12" r="9"/><path d="M12 6v6l4 3"/>',
    book: '<path d="M3 5c4-2 7-1 9 1 2-2 5-3 9-1v14c-4-2-7-1-9 1-2-2-5-3-9-1V5Zm9 1v14"/>',
    bot: '<rect x="3" y="7" width="18" height="13" rx="4"/><path d="M12 7V3m-5 9h.1m9 0h.1m-8 4h8"/>',
    film: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 4v16m10-16v16M3 9h4m-4 6h4m10-6h4m-4 6h4"/>',
    leaf: '<path d="M20 3C8 3 3 8 5 16c7 5 15 0 15-13ZM4 21c3-7 7-11 13-15"/>',
    tool: '<path d="M14 4a6 6 0 0 0-6 8l-5 6 3 3 6-6a6 6 0 0 0 8-7l-4 3-3-3 3-4Z"/>',
    globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5 5 13 0 18-5-5-5-13 0-18Z"/>'
  };
  const groups = [
    ["grid", /^pixel_ui$/], ["paw", /^bestiary$/], ["castle", /^medieval_kingdoms$/],
    ["spark", /^relics$/], ["car", /^racing$/], ["camera", /^photography$/],
    ["coin", /^banking$/], ["flask", /^laboratory$/], ["chip", /^future_tech$/],
    ["film", /^cinema$/], ["building", /^architecture$/], ["utensils", /^asian_cuisine$/],
    ["card", /^collectibles$/], ["book", /^quizzes$/],
    ["paw", /animal|pet|monster/], ["game", /game|casino|slot|dice|card|puzzle|rhythm|rpg|board|hangman|tabletop/],
    ["shield", /moderat|automod|security|permission|verification|staff|armor|power_up|vitals/],
    ["coin", /econom|trading|rarity|achievement|objective|rank|leaderboard|reward/],
    ["code", /program|technology|integration|webhook|utility|log|analytics|form/],
    ["bot", /robot|bot_health|discord_server|guild|server_setup/],
    ["spark", /magic|fantasy|alchemy|rune|chest|loot|dungeon|quest|weapon/],
    ["music", /music|voice|rhythm/], ["heart", /emotion|reaction|gesture|health|status|social/],
    ["ticket", /ticket|giveaway|subscription|invite/], ["leaf", /farm|nature|biome|vegetable|crop|fishing/],
    ["weather", /weather|disaster|season|holiday/], ["map", /explor|travel|transport|place|traffic|space|zodiac/],
    ["book", /study|science|genetic|theater|art_studio/], ["tool", /craft|construct|mining|tool|office|object|shipping/],
    ["clock", /clock|level|notification|bar|arrow/], ["user", /profile|role|profession|group/],
    ["film", /animation|media|pixel|banner/], ["box", /inventory|food|cooking|clothing|material/],
    ["globe", /platform|flag|world|language/]
  ];
  const palette = ["#ae9cff","#62dcca","#ffad78","#ef90c6","#82adff","#e4c46c","#84d49a"];
  function icon(name) {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    for (const [key, value] of Object.entries({viewBox:"0 0 24 24", fill:"none", stroke:"currentColor", "stroke-width":"1.8", "stroke-linecap":"round", "stroke-linejoin":"round", "aria-hidden":"true", focusable:"false"})) svg.setAttribute(key, value);
    svg.innerHTML = paths[name] || paths.grid;
    return svg;
  }
  function color(name) {
    let hash = 0;
    for (const char of name) hash = (hash * 31 + char.charCodeAt(0)) >>> 0;
    return palette[hash % palette.length];
  }
  function category(name) {
    const key = (groups.find(([, pattern]) => pattern.test(name)) || ["grid"])[0];
    const badge = document.createElement("span");
    badge.className = "category-icon";
    badge.style.setProperty("--category-color", color(name));
    badge.append(icon(key));
    badge.setAttribute("aria-hidden", "true");
    return badge;
  }
  function hydrate(root = document) {
    for (const node of root.querySelectorAll("[data-icon]")) node.replaceChildren(icon(node.dataset.icon));
  }
  window.UIIcons = {icon, category, color, hydrate};
  hydrate();
})();

