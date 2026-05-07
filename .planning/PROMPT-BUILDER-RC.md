# Prompt-Builder — Causa Raiz Phase 9 dry-run

**Data:** 2026-05-07
**Trigger:** Phase 9 acceptance gerou 20 PNGs de **CREATINA** ao invés de **ÔMEGA-3**, com cores vermelho/laranja/amarelo em vez do azul Douravita do design_writer.

---

## Sintomas

20 PNGs em `workspace/2026-05-07/omega-3/output/CRT_*.png`. Inspeção visual:
- **Produto mostrado:** "CREATINA Douravita 300g" (preto/dourado) — *errado*, devia ser ômega-3
- **Headline:** "CREATINA PREMIUM PELA METADE DO PREÇO" — *errado*, copy-writer emitiu "ANTES, ESQUECIA TUDO. AGORA NÃO."
- **Preços:** R\$ 89 / R\$ 149 / -40% OFF — *errado*, campanha não tem oferta de preço
- **Cores:** gradiente vermelho→laranja saturado (#E63946 → #FF6B35) + amarelo (#FFD60A) + preto — *errado*, design_writer emitiu palette azul (#1E3A8A) + branco + laranja Douravita (#F59E0B)
- **Layout:** price-drop com selo redondo "-40%" — *errado*, não é fluxo de oferta

## 3 causas encadeadas

### RC-1 — `prompt_builder.py` não faz substituição

**Código** (`plugins/nanobanana/skills/generate-ad/lib/prompt_builder.py:90`):
```python
sections.append("VISUAL DNA:\n" + fmt.body_md.strip() + "\n")
```

`fmt.body_md` é o markdown inteiro do formato (256 linhas no caso de F121). prompt_builder não substitui `{PRODUCT_NAME}`, `{HEADLINE}`, `{NEW_PRICE}`, `{LANGUAGE}` ou nenhuma variável. **Treata como string opaca**.

### RC-2 — Format files misturam template + documentação + exemplo brand-specific

`F121-price-drop-flash-card.md` tem 256 linhas:

| Seção | Linhas | Tipo |
|-------|--------|------|
| Frontmatter (id, aspect_ratios, placements) | ~30 | metadata estrutural |
| Visual DNA descritivo (paleta, tipografia, iluminação) | ~30 | docs humanas + hex literais |
| Layout por aspect ratio | ~25 | docs |
| **Prompt Template Nano Banana Pro** (com `{VARIABLES}`) | ~30 | **template operacional** |
| Variáveis (tabela com tipos + defaults + exemplos) | ~20 | metadata + exemplos creatina |
| **Exemplo Renderizado (Douravita Creatina)** | ~50 | **CONTAMINAÇÃO** literal |
| Variações A/B + Compliance + Export Specs + Erros Comuns | ~70 | docs |

Tudo isso vai pra `body_md`. prompt_builder dumpa tudo. Nano Banana lê:
1. ~50 linhas de exemplo creatina (PRODUCT_NAME: Creatina Douravita 300g, etc.)
2. ~30 linhas de prompt template com `{VARIABLES}` ainda não-substituídas
3. ~50 linhas de outras instruções
4. Por último: 4 linhas de COPY_LOCK + 3 linhas de DESIGN_LOCK

Model **anchored no exemplo** (mais texto + mais específico) e ignorou os locks no fim.

### RC-3 — COPY_LOCK + DESIGN_LOCK estão no fim e fracos

`prompt_builder` adiciona ao FINAL do prompt:
```
COPY LOCK:
HEADLINE (exact, no edits): "ANTES, ESQUECIA TUDO. AGORA NAO."
CTA (exact, no edits): "Quero ver"

DESIGN LOCK:
Palette (use these hex values exactly): #1E3A8A, #FFFFFF, #F59E0B, #1E3A8A
```

Linguagem fraca ("exact, no edits") + posição fraca (depois de 250 linhas de format spec) → model ignora.

## Contaminação cross-format (auditoria)

Grep por "Creatina|R\$ 89|R\$ 149|R\$ 60" nos 432 format files:

| Format | Mentions |
|--------|----------|
| F121 (price-drop) | 7 |
| F122 (review-first) | 7 |
| F123 (free-shipping) | 6 |
| F124 (bundle-kits) | 3 |
| F125 (ugc-screenshot) | 12 |
| F126 (payment-trust) | 4 |
| F127 (compare-at-price) | 6 |
| F128 (inventory-scarcity) | 5 |
| F129 (category-entry) | 4 |
| F130 (new-arrival) | 9 |
| ... | ... |

**Universal**: todos os format files DTC/E-commerce usam Creatina Douravita como template demo. Não é outlier de F121.

## Por que ninguém pegou antes

Phase 3 (Deterministic Pipeline, Apr 2026) landed `prompt_builder.py` + `tests/test_prompt_builder.py`. Os tests verificam:
- Estrutura "FORMAT/VISUAL DNA/COPY LOCK/DESIGN LOCK" (4 sections)
- COPY_LOCK contém headline string corretamente
- DESIGN_LOCK contém palette hex corretamente
- Mesmo input → output byte-idêntico (determinism)

**Nenhum test verifica:**
- Que `{VARIABLES}` foram substituídas
- Que body_md de formato real (não fixture mínimo) não vazaram exemplos brand-specific
- Que o prompt final é tipograficamente coerente (locks NO TOPO, não no fim)
- Smoke-test contra Nano Banana Pro real validando OCR do output

Phase 9 acceptance é literalmente o primeiro contato com formato real + Nano Banana real, e o bug aparece imediatamente.

## Fix — Phase 8.7

### Plano 1 — Format file refactor (separar template de docs)

Cada `.md` ganha um marker explícito:

```markdown
## Prompt Template Nano Banana Pro

```nano-banana-template
Create a high-impact Price-Drop Flash Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: ...

[... apenas o template, sem exemplo, sem documentação extra ...]
```
```

prompt_builder extrai SÓ o conteúdo dentro do bloco ```` ```nano-banana-template ```` e ignora o resto.

OU alternativa: novo arquivo `references/formats/F121-price-drop-flash-card.template.txt` paralelo ao .md. .md vira documentação humana pura.

**Migration:** script automatizado parseia cada `.md`, extrai o bloco `## Prompt Template Nano Banana Pro` → `Prompt Template Nano Banana Pro` block → cria arquivo `.template.txt`. ~432 arquivos × ~5s cada = ~30min de processing automático.

Mover "Exemplo Renderizado Douravita Creatina" pra `tests/fixtures/format-examples/<format-id>-creatina.yaml` (test-only).

### Plano 2 — `prompt_builder` substituição real

Refactor `build_prompt()`:
1. Carregar template via `format_loader.load_format_template(format_id)` → string com `{VARIABLES}`
2. Construir dict de variáveis:
   ```python
   vars = {
       "PRODUCT_NAME": briefing["produto"]["nome"],
       "PRODUCT_HERO_VISUAL": briefing.get("produto_hero_visual",
           f"premium photorealistic {briefing['produto']['categoria']} packaging"),
       "PRODUCT_CATEGORY": briefing["produto"]["categoria"],
       "PRODUCT_STYLE": briefing.get("produto_style", "premium"),
       "HEADLINE": copy_entry["text_lock"]["headline"],
       "CTA_TEXT": copy_entry["text_lock"]["cta_button"],
       "ASPECT_RATIO": criativo["aspect_ratio"],
       "LANGUAGE": "Portuguese (Brazil)",
       "TONE": copy_entry.get("tone", "informative"),
       # Price fields — opcional. Se format requer e briefing não tem, raise.
       "OLD_PRICE": briefing.get("oferta", {}).get("preco_de"),
       "NEW_PRICE": briefing.get("oferta", {}).get("preco_por"),
       "DISCOUNT_PERCENT": briefing.get("oferta", {}).get("desconto_pct"),
       "CURRENCY_SYMBOL": briefing.get("oferta", {}).get("moeda", "R$"),
       "SCARCITY_TAG": briefing.get("oferta", {}).get("scarcity_tag"),
       # Design overrides
       "BRAND_PRIMARY": design_entry["color_lock"].get("texto_principal"),
       "BRAND_BG": design_entry["color_lock"].get("fundo"),
       "BRAND_CTA": design_entry["color_lock"].get("cta_bg"),
       # ... etc
   }
   ```
3. Validar que template contém apenas `{VARIABLES}` que estão no dict (raise `MissingVariableError` se faltam)
4. Render via `template.format_map(vars)` (Python's str.format, com fallback `format_map` que tolera missing keys e raise explicit)
5. **Variant override:** se design_entry tem `BRAND_COLOR_OVERRIDE`, prepend ao template instructing model a substituir cores do format pelo design_lock

Output: prompt operacional curto (~50 linhas), zero placeholders raw, locks no TOPO via `# OVERRIDE — these values must take priority over any defaults below`.

### Plano 3 — Audit + smoke-test live

- Script `scripts/audit_formats.py` que escaneia todos 432 formats e detecta contaminação brand-specific (regex de nomes de produtos, marcas, preços específicos no template operacional)
- Smoke-test live: gerar 3 PNGs (1 ômega-3, 1 outro produto, 1 fixture neutra) → OCR via easyocr → assert que cada PNG contém o nome correto + nenhum tem nomes de outros produtos
- Test fixture: `briefing_omega3.json` + `briefing_genericA.json` para variar
- Custo smoke: ~$0.12 (3 PNGs × $0.04)

## Estimativa

- Plano 1 (format refactor): ~2h dev + 30min processing 432 files
- Plano 2 (prompt_builder): ~1h
- Plano 3 (audit + smoke): ~45min + $0.12 budget
- Total: ~4h dev work + $0.12 PNG budget

## Não confundir com Phase 8.5

Phase 8.5 fixou **research** (pesquisar gerou lixo off-topic). 8.7 fixa **prompt builder** (gerar gerou lixo brand-wrong). Bugs distintos descobertos em fases distintas do mesmo Phase 9 dry-run.

## Status PNGs descartados

20 PNGs gerados ($0.80) **descartados**. Workspace mantido (`workspace/2026-05-07/omega-3/`) — research/copy/design banks ficam pra re-rodar gerar depois do fix.

---
