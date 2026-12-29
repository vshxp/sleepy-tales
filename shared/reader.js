// Leitor de histórias. Cada pasta de história tem um index.html que chama
// startReader("story.json"). Todo o texto da história vem do JSON.
import { t, pickLanguage, saveLanguage, renderLanguageSwitcher } from "./i18n.js";
import { ageBadge, ageLabel } from "./age-badge.js";
import { attachPageTurn } from "./page-turn.js";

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

  const clamp = i => Math.max(0, Math.min(total + 1, i));
  let turnPage = null;

  // Vira a página com animação; um salto maior (ex.: "Ler de novo") também anima uma folha.
  function go(index) {
    index = clamp(index);
    if (index === state.index) return;
    if (!turnPage) return show(index);
    jumpTo = index;
    if (!turnPage(index > state.index ? 1 : -1)) jumpTo = null;  // já há uma folha virando
  }
  let jumpTo = null;

  function show(index) {
    state.index = index;
    jumpTo = null;
    render();
    const top = app.querySelector(".book").getBoundingClientRect().top;
    if (top < 0) window.scrollTo({ top: window.scrollY + top - 12, behavior: "smooth" });
  }

  function setLanguage(lang) {
    state.lang = lang;
    saveLanguage(lang);
    render();
  }

  function pageHTML(index) {
    const s = tr();
    const ui = key => t(state.lang, key);
    let body;
    if (index === 0) {
      body = `
        <figure class="illustration cover-figure">
          <img src="${story.cover}" alt="${esc(s.coverAlt || s.title)}">
          ${ageBadge(story.ageRating, state.lang)}
        </figure>
        <h1 class="story-title">${esc(s.title)}</h1>
        <span class="ornament" aria-hidden="true"></span>
        ${s.author ? `<p class="author">${ui("by")} ${esc(s.author)}</p>` : ""}
        ${s.summary ? `<p class="summary">${esc(s.summary)}</p>` : ""}
        ${story.ageRating ? `<p class="age-text">${ageLabel(story.ageRating, state.lang)}</p>` : ""}
        <div class="nav"><button class="btn primary" data-go="1">${ui("start")} →</button></div>`;
    } else if (index > total) {
      body = `
        <h1 class="the-end">${esc(s.end || ui("theEnd"))}</h1>
        <span class="ornament" aria-hidden="true"></span>
        <div class="nav">
          <button class="btn" data-go="0">↺ ${ui("readAgain")}</button>
          <a class="btn primary" href="../../index.html?lang=${state.lang}">${ui("backHome")}</a>
        </div>`;
    } else {
      const page = story.pages[index - 1];
      const alt = s.imageAlts?.[page.id] || "";
      body = `
        ${page.image ? `<figure class="illustration"><img src="${page.image}" alt="${esc(alt)}"></figure>` : ""}
        <p class="page-text">${esc(pageText(page.id)).replace(/\n/g, "<br>")}</p>
        <div class="nav">
          <button class="btn" data-go="${index - 1}">← ${ui("previous")}</button>
          <span class="page-count">${t(state.lang, "page", { current: index, total })}</span>
          <button class="btn primary" data-go="${index + 1}">${ui("next")} →</button>
        </div>`;
    }
    return `<article class="page">${body}</article>`;
  }

  function bindButtons(root) {
    root.querySelectorAll("[data-go]").forEach(el =>
      el.addEventListener("click", () => go(Number(el.dataset.go)))
    );
  }

  function render() {
    const s = tr();
    const ui = key => t(state.lang, key);
    document.documentElement.lang = state.lang;
    document.title = `${s.title} · Sleepy Tales`;

    app.innerHTML = `
      <header class="topbar">
        <a class="home-link" href="../../index.html?lang=${state.lang}">← ${ui("backHome")}</a>
        <div class="lang-switcher"></div>
      </header>
      <div class="book">${pageHTML(state.index)}</div>`;

    renderLanguageSwitcher(
      app.querySelector(".lang-switcher"),
      languages.map(code => ({ code, name: story.translations[code].languageName || code })),
      state.lang,
      setLanguage
    );

    bindButtons(app);
    const book = app.querySelector(".book");
    turnPage = attachPageTurn(book, {
      canTurn: dir => clamp(state.index + dir) !== state.index,
      makePage: dir => {
        const target = jumpTo ?? clamp(state.index + dir);
        const tpl = document.createElement("template");
        tpl.innerHTML = pageHTML(target).trim();
        return tpl.content.firstElementChild;
      },
      onTurned: dir => show(jumpTo ?? clamp(state.index + dir))
    });
  }

  // Setas do teclado. O gesto de arrastar fica em page-turn.js.
  document.addEventListener("keydown", e => {
    if (e.key === "ArrowRight") go(state.index + 1);
    if (e.key === "ArrowLeft") go(state.index - 1);
  });

  saveLanguage(state.lang);
  render();
}

function esc(str) {
  return String(str).replace(/[&<>"']/g, c => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[c]));
}
