// Página inicial: lista as histórias de stories/index.json.
import { UI_STRINGS, t, pickLanguage, saveLanguage, renderLanguageSwitcher } from "./i18n.js";
import { ageBadge, AGE_BANDS, storyInBand, bandLabel } from "./age-badge.js";

const app = document.getElementById("app");
const uiLanguages = Object.keys(UI_STRINGS);
let lang = pickLanguage(uiLanguages);
let stories = [];
// Filtro de idade: id da faixa (ex.: "3-5") ou null para todas. Vem de ?age= na URL.
let ageFilter = AGE_BANDS.some(b => b.id === new URLSearchParams(location.search).get("age"))
  ? new URLSearchParams(location.search).get("age")
  : null;

function setAgeFilter(id) {
  ageFilter = id;
  const url = new URL(location.href);
  if (id) url.searchParams.set("age", id); else url.searchParams.delete("age");
  history.replaceState(null, "", url);
  render();
}

function renderAgeFilter() {
  // Só mostra as faixas que têm pelo menos uma história.
  const bands = AGE_BANDS.filter(b => stories.some(st => storyInBand(st.data.ageRating, b)));
  if (!bands.length) return "";
  const chip = (id, label, color) => `
    <button type="button" class="age-chip" data-age="${id ?? ""}"
            aria-pressed="${ageFilter === id}" ${color ? `style="--age-color:${color}"` : ""}>
      ${color ? '<span class="age-chip__dot" aria-hidden="true"></span>' : ""}${label}
    </button>`;
  return `
    <div class="age-filter" role="group" aria-label="${t(lang, "filterByAge")}">
      <span class="age-filter__label">${t(lang, "filterByAge")}:</span>
      ${chip(null, t(lang, "allAges"))}
      ${bands.map(b => chip(b.id, bandLabel(b, lang), b.color)).join("")}
    </div>`;
}

async function load() {
  const list = await (await fetch("stories/index.json", { cache: "no-cache" })).json();
  stories = await Promise.all(list.stories.map(async slug => {
    const base = `stories/${slug}/`;
    const data = await (await fetch(base + "story.json", { cache: "no-cache" })).json();
    return { slug, base, data };
  }));
  render();
}

function render() {
  document.documentElement.lang = lang;
  document.title = `${t(lang, "siteTitle")} · ${t(lang, "siteSubtitle")}`;

  const band = AGE_BANDS.find(b => b.id === ageFilter);
  const visible = band ? stories.filter(st => storyInBand(st.data.ageRating, band)) : stories;

  const cards = visible.map(({ base, data }) => {
    const available = Object.keys(data.translations);
    const storyLang = available.includes(lang) ? lang : data.defaultLanguage;
    const s = data.translations[storyLang];
    return `
      <a class="card" href="${base}index.html?lang=${storyLang}">
        <img src="${base}${data.cover}" alt="">
        ${ageBadge(data.ageRating, lang, { size: "sm" })}
        <div class="card-body">
          <h2>${s.title}</h2>
          ${s.summary ? `<p>${s.summary}</p>` : ""}
          <span class="card-langs">${available.map(c => data.translations[c].languageName || c).join(" · ")}</span>
        </div>
      </a>`;
  }).join("");

  app.innerHTML = `
    <header class="topbar">
      <span class="home-link">${t(lang, "siteTitle")}</span>
      <div class="lang-switcher"></div>
    </header>
    <section class="hero">
      <h1>${t(lang, "siteTitle")}</h1>
      <span class="ornament" aria-hidden="true"></span>
      <p>${t(lang, "siteSubtitle")}</p>
    </section>
    <h2 class="section-title">${t(lang, "chooseStory")}</h2>
    ${renderAgeFilter()}
    ${visible.length ? `<div class="grid">${cards}</div>` : `<p class="empty">${t(lang, "noStoriesForAge")}</p>`}`;

  app.querySelectorAll(".age-chip").forEach(el =>
    el.addEventListener("click", () => setAgeFilter(el.dataset.age || null))
  );

  renderLanguageSwitcher(
    app.querySelector(".lang-switcher"),
    uiLanguages.map(code => ({ code, name: UI_STRINGS[code].languageName })),
    lang,
    code => { lang = code; saveLanguage(code); render(); }
  );
}

saveLanguage(lang);
load().catch(err => {
  console.error(err);
  app.innerHTML = `<p class="error">${t(lang, "loadError")}</p>`;
});
