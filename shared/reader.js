// Leitor de histórias. Cada pasta de história tem um index.html que chama
// startReader("story.json"). Todo o texto da história vem do JSON.
import { t, pickLanguage, saveLanguage, renderLanguageSwitcher } from "./i18n.js";
import { ageBadge, ageLabel } from "./age-badge.js";

export async function startReader(storyUrl = "story.json") {
  const app = document.getElementById("app");
  let story;
  try {
    const res = await fetch(storyUrl, { cache: "no-cache" });
    if (!res.ok) throw new Error(res.statusText);
    story = await res.json();
  } catch (err) {
    console.error(err);
    app.innerHTML = `<p class="error">${t(pickLanguage(["pt-BR", "en", "es"]), "loadError")}</p>`;
    return;
  }

  const languages = Object.keys(story.translations);
  const state = {
    lang: pickLanguage(languages, story.defaultLanguage),
    // 0 = capa, 1..N = páginas, N+1 = fim
    index: 0
  };

  const total = story.pages.length;

  function tr() {
    return story.translations[state.lang];
  }

  // Texto da página no idioma atual, com fallback para o idioma padrão.
  function pageText(pageId) {
    return tr().pages?.[pageId]
      ?? story.translations[story.defaultLanguage].pages[pageId]
      ?? "";
  }

  function go(index) {
    state.index = Math.max(0, Math.min(total + 1, index));
    render();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function setLanguage(lang) {
    state.lang = lang;
    saveLanguage(lang);
    render();
  }

  function render() {
    const s = tr();
    const ui = key => t(state.lang, key);
    document.documentElement.lang = state.lang;
    document.title = `${s.title} · Sleepy Tales`;

    let body;
    if (state.index === 0) {
      body = `
        <figure class="illustration cover-figure">
          <img src="${story.cover}" alt="${esc(s.coverAlt || s.title)}">
          ${ageBadge(story.ageRating, state.lang)}
        </figure>
        <h1 class="story-title">${esc(s.title)}</h1>
        ${s.author ? `<p class="author">${ui("by")} ${esc(s.author)}</p>` : ""}
        ${s.summary ? `<p class="summary">${esc(s.summary)}</p>` : ""}
        ${story.ageRating ? `<p class="age-text">${ageLabel(story.ageRating, state.lang)}</p>` : ""}
        <div class="nav"><button class="btn primary" data-go="1">${ui("start")} →</button></div>`;
    } else if (state.index > total) {
      body = `
        <h1 class="story-title">${esc(s.end || ui("theEnd"))}</h1>
        <p class="moon-end" aria-hidden="true">🌙</p>
        <div class="nav">
          <button class="btn" data-go="0">↺ ${ui("readAgain")}</button>
          <a class="btn primary" href="../../index.html?lang=${state.lang}">${ui("backHome")}</a>
        </div>`;
    } else {
      const page = story.pages[state.index - 1];
      const alt = s.imageAlts?.[page.id] || "";
      body = `
        ${page.image ? `<figure class="illustration"><img src="${page.image}" alt="${esc(alt)}"></figure>` : ""}
        <p class="page-text">${esc(pageText(page.id)).replace(/\n/g, "<br>")}</p>
        <div class="nav">
          <button class="btn" data-go="${state.index - 1}">← ${ui("previous")}</button>
          <span class="page-count">${t(state.lang, "page", { current: state.index, total })}</span>
          <button class="btn primary" data-go="${state.index + 1}">${ui("next")} →</button>
        </div>`;
    }

    app.innerHTML = `
      <header class="topbar">
        <a class="home-link" href="../../index.html?lang=${state.lang}">☾ ${ui("backHome")}</a>
        <div class="lang-switcher"></div>
      </header>
      <article class="page">${body}</article>`;

    renderLanguageSwitcher(
      app.querySelector(".lang-switcher"),
      languages.map(code => ({ code, name: story.translations[code].languageName || code })),
      state.lang,
      setLanguage
    );

    app.querySelectorAll("[data-go]").forEach(el =>
      el.addEventListener("click", () => go(Number(el.dataset.go)))
    );
  }

  // Navegação pelo teclado (setas) e por gesto de deslizar.
  document.addEventListener("keydown", e => {
    if (e.key === "ArrowRight") go(state.index + 1);
    if (e.key === "ArrowLeft") go(state.index - 1);
  });
  let touchX = null;
  document.addEventListener("touchstart", e => { touchX = e.touches[0].clientX; }, { passive: true });
  document.addEventListener("touchend", e => {
    if (touchX === null) return;
    const dx = e.changedTouches[0].clientX - touchX;
    if (Math.abs(dx) > 60) go(state.index + (dx < 0 ? 1 : -1));
    touchX = null;
  });

  saveLanguage(state.lang);
  render();
}

function esc(str) {
  return String(str).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}
