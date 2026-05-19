# character.md — gpt-image-2/text-to-image prompt template

**Provider canônico v1 (2026-05-19):** `openai/gpt-image-2/text-to-image` via Wavespeed.

> **Histórico:** versão anterior usava Lumalabs `uni-1-max`. Smoke real 2026-05-19 com mesmo prompt mostrou que `uni-1-max` amplifica detalhes etários (manchas faciais, sulcos pesados, olheiras escuras) — uma mulher de 67 sai parecendo 75+. Mesma chamada via `gpt-image-2/text-to-image` entregou aparência natural de 67 vibrante. Decisão: trocar provider de character pra gpt-image-2.

Este template produz o **character keyframe** — uma única imagem 9:16 (head and shoulders ou 3/4 shot) usada como `IMAGE1` em todos os boards downstream. A imagem **NÃO contém o produto** — produto entra a partir dos boards via `IMAGE2`.

---

## Template

```
A natural, beautiful {age}-year-old {ethnicity} woman with a warm, friendly face — naturally beautiful in a vibrant, approachable way. Hair: {hair}. Wearing: {outfit}. Standing in {setting}. {style_anchor}. Head and shoulders fill the frame, slight handheld tilt, looking slightly off-camera with a natural warm smile, caught mid-thought. Healthy vibrant skin, bright clear eyes, soft natural makeup. Solo subject, no products in hand, no on-image text, no watermark, no logo on clothing.
```

**Total: ~80 palavras.** Calibrado em smoke real — versão de 280 palavras causava aging amplificado mesmo em gpt-image-2 (sobrecarga de qualificadores DR-cosméticos). Versão de 60 palavras (sem `"attractive, naturally beautiful"`) gerava mulheres pouco confiáveis ou "feias" — beauty floor é load-bearing.

### Variáveis (placeholders)

Todos vêm do `briefing.yaml` via `character.py::_build_template_vars_from_briefing()`. **Não há defaults invisíveis** — pipeline aborta com `[ABORT 0.1]` se faltar campo.

| Placeholder | Fonte (briefing) | Exemplo | Notas |
|---|---|---|---|
| `{age}` | `personagem.age` | `67` | Idade EXATA. Range 18-99. |
| `{ethnicity}` | `personagem.ethnicity` | `Brazilian, light brown skin` | Manter em inglês — gpt-image-2 responde melhor. |
| `{hair}` | `personagem.hair` | `shoulder-length warm chestnut with subtle silver at temples` | Descritor factual; evitar `"salt-and-pepper"` (gatilho de aging amplificado). |
| `{outfit}` | `personagem.outfit` | `cream silk blouse, crewneck, three-quarter sleeves, no logos` | Sempre fechado, sem decote — reduz NSFW retries. |
| `{setting}` | derivado de `local.tipo` + `local.paleta` + `local.hora_do_dia` (concatenação em `character.py`) | `modern São Paulo apartment kitchen, with warm neutrals — cream cabinetry, light oak floor, white marble countertop, late morning soft daylight from a left window` | Direcionar luz torna a cena menos estúdio. |
| `{style_anchor}` | constante em `character.py::_STYLE_ANCHOR` (skill-wide) | `iPhone front-facing camera at arm's length, natural phone-sensor grain, no retouch` | Âncora UGC — único valor canônico. |

**Não passamos `personagem.distinctive_features` e `personagem.vibe` no template** — no smoke 19/05, esses appendices longos sobrecarregavam o prompt e degradavam a beleza. Hoje ficam só no `state.briefing` pra documentação, não entram no prompt.

---

## API params

```
endpoint:       https://api.wavespeed.ai/api/v3/openai/gpt-image-2/text-to-image
auth:           Authorization: Bearer $WAVESPEED_KEY
payload:
  prompt:       <template renderizado>
  aspect_ratio: "9:16"
  output_format: "png"
```

Custo: ~$0.20/imagem (a confirmar via smoke). Polling: `GET /api/v3/predictions/<id>/result` até `data.status == "completed"`.

Output URL TTL: tratar como <24h, baixar imediatamente.

---

## Regras visuais obrigatórias

- 9:16 vertical, fotorrealista — declarado via `aspect_ratio` param + `iPhone phone-selfie` no prompt.
- Rosto totalmente visível, olhando ligeiramente fora da lente, sorriso natural suave.
- **Modesty constraints (NSFW guard):** decote fechado, mangas mínimo até cotovelo, sem cleavage, sem roupas justas ou reveladoras. Reduz retries por moderação.
- Sem texto sobreposto, sem watermark, sem logo no outfit.
- Sem outras pessoas no frame.
- Sem produtos na mão ou no fundo — produto entra só nos boards via `IMAGE2`.

---

## SAFE_OUTFIT_SUFFIX (NSFW retry tier 1)

Quando Wavespeed retorna `data.status == "failed"` com `data.error` indicando moderação:

```
Conservatively dressed in a long-sleeve crewneck top, fabric covers the collarbones fully, no skin exposed below the neckline, modest relaxed homely styling.
```

Anexar ao final do prompt e re-submeter.

---

## Anti-patterns (gatilhos confirmados no smoke 19/05)

Estes termos no prompt **degradam o character keyframe** quando usados com gpt-image-2:

- **Idealização editorial DR**: `"Globo novela cast for senior roles"`, `"advertising-campaign-grade casting"`, `"NOT stock-photo grandma"` — empurra pra mulher madura idealizada com manchas/sulcos amplificados.
- **Negações que evocam conceito**: `"NOT a grandmother stereotype"`, `"not old"`, `"NOT vovó"`. Modelo de difusão fixa no substantivo evocado.
- **Descritor de manutenção etária**: `"professional cut and color, well-maintained"`, `"Classe A-B brasileira aesthetic — refined, educated, polished"` — registro "senhora cuidada de alto padrão" amplifica idade.
- **Adjetivos editoriais**: `"flawless"`, `"radiant"`, `"glowing skin"`, `"cinematic lighting"`, `"professional headshot"`, `"model-quality face proportions"`. Empurram pra registro publicitário artificial.
- **Joias/manicure descritas**: `"Quality jewelry (subtle gold earrings, simple chain). Manicured nails (clear or nude polish)"` — gpt-image-2 já tende a um padrão refinado; reforçar gera "matrona cosmética".
- **`"smiling at the camera"`** como expressão — gera foto de passaporte. Usar `"natural warm smile, caught mid-thought"`.

### ✅ OK manter (beauty floor):

- `"attractive"`, `"naturally beautiful"`, `"warm friendly face"`, `"vibrant, approachable"` — sem isso, smoke gerou mulheres pouco confiáveis (feedback 19/05 reforçado em 2026-05-18).
- `"Healthy vibrant skin, bright clear eyes, soft natural makeup"` — beauty floor positivo sem ser editorial.
- `"iPhone front-facing camera, natural phone-sensor grain, no retouch"` — âncora UGC essencial.
