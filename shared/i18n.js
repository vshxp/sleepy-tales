// Utilitários de internacionalização compartilhados por todas as páginas.
// Para adicionar um idioma à interface, inclua uma nova entrada em UI_STRINGS.

export const UI_STRINGS = {
  "pt-BR": {
    languageName: "Português",
    siteTitle: "Sleepy Tales",
    siteSubtitle: "Histórias para sonhar",
    chooseStory: "Escolha uma história",
    read: "Ler",
    start: "Começar",
    previous: "Anterior",
    next: "Próxima",
    readAgain: "Ler de novo",
    backHome: "Todas as histórias",
    by: "por",
    page: "Página {current} de {total}",
    theEnd: "Fim",
    language: "Idioma",
    loadError: "Não foi possível carregar a história.",
    ageUnit: "anos",
    ageFrom: "Idade recomendada: a partir de {min} anos",
    ageRange: "Idade recomendada: de {min} a {max} anos",
    filterByAge: "Filtrar por idade",
    allAges: "Todas",
    noStoriesForAge: "Ainda não há histórias para essa idade."
  },
  "en": {
    languageName: "English",
    siteTitle: "Sleepy Tales",
    siteSubtitle: "Stories to dream about",
    chooseStory: "Choose a story",
    read: "Read",
    start: "Start",
    previous: "Previous",
    next: "Next",
    readAgain: "Read again",
    backHome: "All stories",
    by: "by",
    page: "Page {current} of {total}",
    theEnd: "The End",
    language: "Language",
    loadError: "Could not load the story.",
    ageUnit: "years",
    ageFrom: "Recommended age: {min} and up",
    ageRange: "Recommended age: {min} to {max} years",
    filterByAge: "Filter by age",
    allAges: "All",
    noStoriesForAge: "No stories for this age yet."
  },
  "es": {
    languageName: "Español",
    siteTitle: "Sleepy Tales",
    siteSubtitle: "Cuentos para soñar",
    chooseStory: "Elige un cuento",
    read: "Leer",
    start: "Empezar",
    previous: "Anterior",
    next: "Siguiente",
    readAgain: "Leer otra vez",
    backHome: "Todos los cuentos",
    by: "por",
    page: "Página {current} de {total}",
    theEnd: "Fin",
    language: "Idioma",
    loadError: "No se pudo cargar el cuento.",
    ageUnit: "años",
    ageFrom: "Edad recomendada: desde {min} años",
    ageRange: "Edad recomendada: de {min} a {max} años",
    filterByAge: "Filtrar por edad",
    allAges: "Todas",
    noStoriesForAge: "Todavía no hay cuentos para esta edad."
  }
};

export const DEFAULT_LANGUAGE = "pt-BR";
const STORAGE_KEY = "sleepy-tales:lang";

/** Texto da interface no idioma pedido, com fallback para o idioma padrão. */
export function t(lang, key, vars = {}) {
  const dict = UI_STRINGS[lang] || UI_STRINGS[DEFAULT_LANGUAGE];
  let text = dict[key] ?? UI_STRINGS[DEFAULT_LANGUAGE][key] ?? key;
  for (const [k, v] of Object.entries(vars)) text = text.replace(`{${k}}`, v);
  return text;
}

/**
 * Escolhe o idioma entre os disponíveis, nesta ordem:
 * ?lang= na URL → escolha salva → idioma do navegador → padrão.
 */
export function pickLanguage(available, fallback = DEFAULT_LANGUAGE) {
  const candidates = [
    new URLSearchParams(location.search).get("lang"),
    safeStorage(() => localStorage.getItem(STORAGE_KEY)),
    ...(navigator.languages || [navigator.language])
  ].filter(Boolean);

  for (const wanted of candidates) {
    const exact = available.find(l => l.toLowerCase() === wanted.toLowerCase());
    if (exact) return exact;
    const base = wanted.split("-")[0].toLowerCase();
    const partial = available.find(l => l.split("-")[0].toLowerCase() === base);
    if (partial) return partial;
  }
  return available.includes(fallback) ? fallback : available[0];
}

export function saveLanguage(lang) {
  safeStorage(() => localStorage.setItem(STORAGE_KEY, lang));
  const url = new URL(location.href);
  url.searchParams.set("lang", lang);
  history.replaceState(null, "", url);
  document.documentElement.lang = lang;
}

/** Desenha um botão para cada idioma; chama onChange(lang) ao tocar. */
export function renderLanguageSwitcher(container, languages, current, onChange) {
  container.innerHTML = "";
  container.setAttribute("role", "group");
  container.setAttribute("aria-label", t(current, "language"));
  for (const { code, name } of languages) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "lang-btn";
    btn.textContent = name;
    btn.lang = code;
    btn.setAttribute("aria-pressed", String(code === current));
    btn.addEventListener("click", () => {
      if (code !== current) onChange(code);
    });
    container.appendChild(btn);
  }
}

function safeStorage(fn) {
  try { return fn(); } catch { return null; }
}
