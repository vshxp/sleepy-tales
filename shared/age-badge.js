// Selo de idade recomendada.
// No story.json: "ageRating": { "min": 3 } ou "ageRating": { "min": 3, "max": 6 }
import { t } from "./i18n.js";

// Cor do selo por faixa etária (idade mínima).
const BANDS = [
  { upTo: 2, color: "#4caf7a" },   // bebês
  { upTo: 5, color: "#2fa3c4" },   // pré-escola
  { upTo: 8, color: "#5b6ee1" },   // primeiros anos de leitura
  { upTo: Infinity, color: "#9b59c9" }
];

export function ageBadge(rating, lang, { size = "md" } = {}) {
  if (!rating || typeof rating.min !== "number") return "";
  const { min, max } = rating;
  const hasMax = typeof max === "number" && max > min;
  const color = BANDS.find(b => min <= b.upTo).color;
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
