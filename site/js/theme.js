const themes = ["light", "dark"];
const link = document.getElementById("theme");

let saved = null;
try { saved = localStorage.getItem("theme"); } catch (e) {}

const fallback = matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
const current = themes.includes(saved) ? saved : fallback;
link.href = `/site/css/themes/${current}.css`;

document.addEventListener("DOMContentLoaded", () => {
  const select = document.getElementById("theme-select");
  if (!select) return;
  select.value = current;
  select.addEventListener("change", () => {
    link.href = `/site/css/themes/${select.value}.css`;
    try { localStorage.setItem("theme", select.value); } catch (e) {}
  });
});