// Selo de idade recomendada.
// No story.json: "ageRating": { "min": 3 } ou "ageRating": { "min": 3, "max": 6 }
import { t } from "./i18n.js";

// Faixas etárias: definem a cor do selo (pela idade mínima) e os filtros da página inicial.
export const AGE_BANDS = [
  { id: "0-2", min: 0, max: 2, color: "#4caf7a" },          // bebês
  { id: "3-5", min: 3, max: 5, color: "#2fa3c4" },          // pré-escola
  { id: "6-8", min: 6, max: 8, color: "#5b6ee1" },          // primeiros anos de leitura
  { id: "9+", min: 9, max: Infinity, color: "#9b59c9" }
];

/** A história serve para alguma idade dessa faixa? ("4+" entra em 3–5, 6–8 e 9+) */
export function storyInBand(rating, band) {
  if (!rating || typeof rating.min !== "number") return false;
  const max = typeof rating.max === "number" ? rating.max : Infinity;
  return rating.min <= band.max && max >= band.min;
}

/** Nome curto da faixa, ex.: "3–5 anos" ou "9+ anos". */
export function bandLabel(band, lang) {
  const value = band.max === Infinity ? `${band.min}+` : `${band.min}–${band.max}`;
  return `${value} ${t(lang, "ageUnit")}`;
}

export function ageBadge(rating, lang, { size = "md" } = {}) {
  if (!rating || typeof rating.min !== "number") return "";
  const { min, max } = rating;
  const hasMax = typeof max === "number" && max > min;
  const color = AGE_BANDS.find(b => min <= b.max).color;
  const value = hasMax ? `${min}–${max}` : `${min}+`;
  const label = ageLabel(rating, lang);
  return `
    <span class="age-badge age-badge--${size}" style="--age-color:${color}"
          role="img" aria-label="${label}" title="${label}">
      <span class="age-badge__value" aria-hidden="true">${value}</span>
      <span class="age-badge__unit" aria-hidden="true">${t(lang, "ageUnit")}</span>
    </span>`;
}

/** Frase completa, ex.: "Idade recomendada: de 3 a 6 anos". */
export function ageLabel({ min, max }, lang) {
  return typeof max === "number" && max > min
    ? t(lang, "ageRange", { min, max })
    : t(lang, "ageFrom", { min });
}
