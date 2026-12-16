// Página inicial: lista as histórias de stories/index.json.
import { UI_STRINGS, t, pickLanguage, saveLanguage, renderLanguageSwitcher } from "./i18n.js";
import { ageBadge } from "./age-badge.js";

const app = document.getElementById("app");
const uiLanguages = Object.keys(UI_STRINGS);
let lang = pickLanguage(uiLanguages);
let stories = [];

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

  const cards = stories.map(({ base, data }) => {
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
      <span class="home-link">☾ ${t(lang, "siteTitle")}</span>
      <div class="lang-switcher"></div>
    </header>
    <section class="hero">
      <h1>${t(lang, "siteTitle")}</h1>
      <p>${t(lang, "siteSubtitle")}</p>
    </section>
    <h2 class="section-title">${t(lang, "chooseStory")}</h2>
    <div class="grid">${cards}</div>`;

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
