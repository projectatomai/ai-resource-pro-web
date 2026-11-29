(() => {
  "use strict";
  const filters = document.querySelector("[data-filters]");
  if (!filters) return;
  const cards = [...document.querySelectorAll("[data-entry]")];
  const search = filters.querySelector("[data-search]");
  const selectors = ["track", "level", "format"].map(key => [key, filters.querySelector(`[data-${key}]`)]);
  const counter = document.querySelector("[data-count]");
  const update = () => {
    const words = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let shown = 0;
    cards.forEach(card => {
      const text = card.textContent.toLowerCase();
      const include = words.every(word => text.includes(word)) && selectors.every(([key, select]) => !select.value || card.dataset[key] === select.value);
      card.hidden = !include;
      if (include) shown++;
    });
    counter.textContent = shown ? `${shown} tutorial${shown === 1 ? "" : "s"}` : "No tutorials match those filters.";
  };
  filters.hidden = false;
  filters.addEventListener("input", update);
  update();
})();
