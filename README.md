# Sleepy Tales

Histórias infantis publicadas com GitHub Pages, com troca de idioma por botão.

## Estrutura

```
index.html                  → página inicial (lista as histórias)
shared/
  i18n.js                   → textos da interface (botões etc.) e escolha de idioma
  age-badge.js              → selo de idade recomendada (lacre de cera)
  reader.js                 → leitor usado por todas as histórias
  page-turn.js              → efeito de virar a página (arrastando com o dedo ou o mouse)
  fonts/                    → fontes medievais (MedievalSharp, UnifrakturMaguntia, IM Fell English)
  img/                      → ornamentos (cantoneiras e divisor)
  home.js                   → lógica da página inicial
  style.css                 → visual comum
stories/
  index.json                → lista das pastas de histórias exibidas na página inicial
  a-estrela-sonolenta/      → uma pasta por história
    index.html              → página da história (só carrega o leitor)
    story.json              → enredo e traduções
    assets/                 → imagens da história
```

## Visual

O site imita um livro antigo: papel envelhecido, molduras douradas, títulos em letra medieval e uma letra capitular gótica no começo de cada página.
Para virar a página, é só arrastar a folha para o lado (no celular, com o dedo): ela dobra a partir do canto e acompanha o movimento.
Os botões "Anterior"/"Próxima" e as setas do teclado viram a página com a mesma animação. Quem ativa "reduzir movimento" no aparelho troca de página sem animação.

As ilustrações são SVG gerados por código; veja `tools/ilustracoes/`.

## Como funciona o `story.json`

As páginas (e suas imagens) são definidas uma vez só; o texto de cada idioma fica em `translations`, ligado às páginas pelo `id`:

```json
{
  "defaultLanguage": "pt-BR",
  "cover": "assets/capa.svg",
  "pages": [{ "id": "p1", "image": "assets/pagina-1.svg" }],
  "translations": {
    "pt-BR": { "languageName": "Português", "title": "...", "pages": { "p1": "Texto..." } },
    "en":    { "languageName": "English",   "title": "...", "pages": { "p1": "Text..." } }
  }
}
```

Campos opcionais por idioma: `author`, `summary`, `coverAlt`, `imageAlts` (descrição das imagens para leitores de tela) e `end` (texto da tela final).

## Selo de idade recomendada

Cada história pode indicar a idade recomendada em `ageRating`, no `story.json`:

```json
"ageRating": { "min": 3, "max": 6 }   // selo "3–6 anos"
"ageRating": { "min": 4 }             // selo "4+ anos"
```

O selo aparece no canto da capa (na página inicial e na história), com a frase completa abaixo do resumo, traduzido no idioma escolhido. A cor muda pela idade mínima: verde (0–2), azul-claro (3–5), azul (6–8) e roxo (9+). Sem `ageRating`, nenhum selo é exibido.

### Filtro por idade

A página inicial mostra botões para filtrar as histórias pelas mesmas faixas dos selos (0–2, 3–5, 6–8 e 9+ anos). Uma história aparece em todas as faixas que a sua idade recomendada alcança: "3–6" aparece em 3–5 e em 6–8; "4+" aparece em 3–5, 6–8 e 9+. Só aparecem os botões das faixas que têm pelo menos uma história.

O filtro fica no link (`?age=3-5`), então dá para compartilhar a lista já filtrada. As faixas e cores ficam em `AGE_BANDS`, no arquivo `shared/age-badge.js`.

## Traduzir uma história

1. Abra o `story.json` da história.
2. Copie o bloco de `translations["pt-BR"]` e cole com o código do novo idioma (ex.: `"es"`).
3. Troque `languageName` (ex.: `"Español"`) e traduza os textos.

O botão do novo idioma aparece sozinho na tela. Página sem tradução mostra o texto do idioma padrão.
Se o idioma também não existir na interface (botões "Próxima", "Anterior"...), adicione-o em `UI_STRINGS`, no arquivo `shared/i18n.js`.

## Adicionar uma nova história

1. Copie a pasta `stories/a-estrela-sonolenta` com outro nome (ex.: `stories/o-urso-dorminhoco`).
2. Troque as imagens em `assets/` e edite o `story.json`.
3. Adicione o nome da pasta em `stories/index.json`.

## Idioma escolhido

A ordem é: parâmetro `?lang=` na URL → última escolha (salva no navegador) → idioma do navegador → idioma padrão da história.
Assim dá para compartilhar o link já no idioma certo, por exemplo `.../stories/a-estrela-sonolenta/?lang=en`.

## Testar localmente

As páginas carregam JSON com `fetch`, que não funciona abrindo o arquivo direto (`file://`). Rode um servidor simples:

```bash
python3 -m http.server 8000
# abra http://localhost:8000
```

## Publicar

Em **Settings → Pages**, escolha *Deploy from a branch*, branch `main`, pasta `/ (root)`.
