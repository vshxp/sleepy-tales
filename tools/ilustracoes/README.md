# Gerador de ilustrações

As ilustrações (SVG) das histórias são desenhadas por código, sem programas externos: só Python 3.

- `art.py`: os desenhos (céu, castelo, princesas, bichinhos, objetos) e o acabamento de papel antigo.
- `stories.py`: as 10 histórias de princesas, com as cenas de cada página e os textos em pt-BR e en.
- `estrela.py`: as imagens de "A Estrela Sonolenta".

Para gerar de novo, a partir da raiz do repositório:

```bash
python3 tools/ilustracoes/stories.py .
python3 tools/ilustracoes/estrela.py stories/a-estrela-sonolenta/assets
```

Atenção: `stories.py` também reescreve o `story.json` dessas 10 histórias com os textos que estão nele.
Se você traduzir ou editar uma história direto no `story.json`, faça a mesma mudança no `stories.py`
(ou gere só as imagens e descarte a mudança no JSON com `git checkout`).
