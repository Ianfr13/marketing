---
description: 10 criativos estáticos (2 ângulos × 5 etapas de funil, 5 formatos distintos) — da oferta fechada até a imagem aprovada.
---

Rodar o processo de anúncios de ponta a ponta:
`${CLAUDE_PLUGIN_ROOT}/skills/offer-research/references/plano-criativos-estaticos.md`

**Pré-requisito (não começar sem):** oferta fechada + persona/ângulo ranqueados
(`/offer-copy:offer-research`). Se `.offer/*/briefing/` não tiver brief + personas, pare e
rode `/offer-copy:offer-research` primeiro.

Os 6 passos, na ordem, com as duas travas humanas:

1. Pesquisa AMPLA de referência → extrair **estrutura**, não copy.
   **GetHookd via script** (não montar `search_ads` na mão — ele já faz as duas
   geos, retry no 504, dedup e ranking por público):
   ```
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_search.py \
     --br "<query pt-BR>" --us "<query inglês>" --idade <lo-hi do briefing> \
     --faixas 55-64,65 --score winning,optimized --ranking impressions \
     --percentil 50 --ativos --por-marca 1 --colapsar \
     --limit 20 --out .offer/<oferta>/briefing/ads --baixar
   ```
   Ajuste `--faixas` ao avatar. Sem esses filtros a busca traz lixo. Exit 2 =
   combinação de filtro inválida, corrija (não gastou crédito). Complementar com
   **SwipeFlow** (`format=anuncios`, assets `image`). Só leitura no GetHookd.
2. `selecao-referencias.html` → **trava 1: o humano escolhe as estruturas.** Não montar a matriz antes.
2b. **Matéria-prima da copy** — antes de escrever hook nenhum:
   ```
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_copy.py .offer/<oferta> --persona "<persona>"
   ```
   Devolve **material** (dor, fala do avatar, mecanismo, prova, oferta, objeção,
   trava — cada um com a fonte, que vai em `Fonte da frase`), **benchmark** (o que
   os anúncios no ar dizem) e **fundamentos** (28 moldes de promessa). Hook =
   molde preenchido com material real; frase que o avatar já disse ganha de frase
   inventada. Escrever o anúncio inteiro: headline, texto primário e CTA.
3. Matriz: **2 levas de 5**, uma por ângulo — `1 dor · 2 conteúdo · 3 mecanismo ·
   4 prova · 5 oferta+garantia` (TOFU→MOFU→BOFU). Hooks dos 27 moldes de
   `${CLAUDE_PLUGIN_ROOT}/references/construcao-de-promessa.md`. **Escrever os 5 hooks juntos, em ordem:**
   cada um fecha o loop do anterior e abre o próximo. E **cada peça com formato de
   criativo e referência DIFERENTES das outras 4. **Formato é livre e sai do
   benchmark** — nome que descrever o que a referência faz. A copy acompanha a
   referência (print de conversa fala em 1ª pessoa, gráfico leva número no hook,
   arte de texto gigante pede headline curta); o validador avisa, não trava** — leva de clones vira cluster de
   Entity-ID no Meta.
4. Um brief por anúncio (`${CLAUDE_PLUGIN_ROOT}/skills/offer-research/assets/anuncio-brief-template.md`): loop que fecha/abre +
   formato do criativo (único na leva). **Antes do prompt, baixar a referência escolhida pra
   `ads/refs/[ID].jpg` e LER a imagem** (Read no arquivo) — o prompt descreve o que
   você viu (layout, composição, onde fica o texto, qual o elemento de prova), não o
   que a URL sugere. O prompt é **JSON** (schema no template), em inglês, todas as
   chaves preenchidas; só `text_on_image.headline` fica em pt-BR e tem que ser
   idêntico ao hook da copy.
4b. **Gate — roda sozinho, e você roda antes também.** Um hook `PreToolUse` em
   `mcp__wavespeed__*` bloqueia a geração se os briefs tiverem erro, então não
   tente "gerar pra ver": rode você mesmo primeiro e chegue no passo 5 limpo.
   ```
   python3 ${CLAUDE_PLUGIN_ROOT}/scripts/ads_validate.py .offer/<oferta>/briefing/ads
   ```
   Exit ≠ 0 → **não gerar nenhuma imagem**. Corrigir exatamente os ERROs listados
   (campo em branco, placeholder do template, sequência 1→5 furada, prompt em
   português ou sem seção, hook divergente do TEXT ON IMAGE, idade fora do
   público-alvo do briefing, linguagem proibida, número sem fonte, peça 5 sem
   nome da oferta/garantia, **produto físico em oferta digital**, clone visual
   entre peças) e rodar de novo até exit 0. Não justificar, não
   "considerar aceitável", não pular: corrigir e rerodar.
5. Gerar com wavespeed `image_to_image`, modelo **`openai/gpt-image-2/edit`**, sempre
   com `output_directory` em `ads/gen` (o gate lê daí). **Cada peça usa a referência
   dela e as 5 rodam em PARALELO** — nenhuma é input de outra. "Service is busy" →
   retry. Sem `WAVESPEED_API_KEY` no env as tools não existem: pare e avise.
6. `selecao-geradas.html` → **trava 2: o humano aprova ou manda regerar** (anotar o
   ajuste no brief). Olhar cada imagem caçando: produto/marca de terceiro vazado da
   referência, duas peças que viraram clone, texto ilegível, fragilidade.

Travas de conteúdo (blocking): continuidade de copy nos 5 (loop) e diversidade
(formato/referência/hook distintos, um ângulo por leva);
verdade com fonte ou `[A CONFIRMAR]`; vitalidade,
nunca fragilidade/"velhice"; um desejo + um mecanismo por criativo; referência é
estrutura, nunca o rosto de terceiro.

## Rota B — arte montada em SVG (sem modelo de imagem)

Os passos 4 e 5 acima são a **rota A** (brief JSON → wavespeed). Quando a peça é
**carregada de texto** — infográfico, lista numerada, quote card, grid de dias,
split de comparação, carrossel — use a **rota B**: montar o SVG e converter em PNG.
Modelo de imagem erra tipografia, vaza produto/marca de terceiro da referência e
custa crédito; SVG dá texto legível, arquivo editável e diff. Wavespeed continua
sendo a rota certa pra **foto realista** (cena, pessoa, ambiente).

Artefatos da rota B, na mesma pasta `ads/`:

| Arquivo | O que é |
|---------|---------|
| `plano-criativos-[produto].md` | tabela sob `## Matriz`: `ID · **Ref** · Funil · Ângulo · Estrutura · Formato · Hook na arte · Primary text · CTA` + as travas da leva |
| `analise-referencias.md` | **uma seção por ID** com a análise da referência daquela peça (ver abaixo) |
| `copy-anuncios.md` | copy completa, uma seção por ID |
| `gen/svg/<ID>-<slug>.svg` | fonte editável |
| `gen/prod/<ID>-<slug>.png` | arte final (carrossel: `gen/prod/car1/slide-1..5.png`) |
| `meta-ads-copy-sheet.csv` | planilha de subida |

**A arte é modelagem da referência, não inspirada nela.** A referência que o humano
escolheu na trava 1 não pode virar uma palavra na coluna `Estrutura` e sumir — foi
assim que uma leva inteira saiu com uma fonte só e duas cores só. Antes de montar o
SVG, **baixar e LER a imagem** (Read no arquivo) e registrar em `analise-referencias.md`,
por peça, o mesmo que a rota A guarda em `reference_analysis`:

| Campo | O que anotar |
|-------|--------------|
| `ref` | arquivo em `refs/` — **um por peça, nunca repetido na leva** |
| `layout` | onde cada bloco senta, em que proporção |
| `hierarquia` | o que o olho lê 1º, 2º, 3º |
| `texto` | posição, peso, quanto ocupa da arte |
| `prova` | qual é o elemento de prova e onde fica |
| `paleta` | as cores **da referência** — é daqui que sai a cor da peça |
| `tipografia` | serifada/sem serifa, condensada/larga, peso |
| `por que funciona` | a razão da estrutura, em uma frase |

O SVG reproduz **estrutura e lógica de leitura**; o que muda é a copy, o mecanismo e
a marca. Nunca copiar texto da referência, nunca o rosto de terceiro, nunca
logo/embalagem de outra marca — isso continua valendo.

**Nada de paleta fixa.** Cada anúncio pode ser de uma cor diferente e deve ser: cor,
fonte e enquadramento saem da referência **daquela** peça. Bloco de direção de arte
compartilhado pelas 10 (mesma cena, mesma luz, mesma paleta, mesma família
tipográfica) é o erro que achata a leva — dez estruturas no papel, um anúncio no
feed, cluster de Entity-ID no Meta e entrega pior.

**Mesmo validador, mesmo gate** — `ads_validate.py <dir>` detecta a rota sozinho
(tem `anuncio-*.md` → A; senão `plano-criativos*.md` → B) e cobra as mesmas travas:
linguagem proibida, número sem fonte, oferta/garantia na peça de fundo, e
**Estrutura distinta entre peças** (duas iguais = clone = cluster de Entity-ID).
Erro específico da rota B: peça na matriz sem PNG em `gen/prod`, sem seção em
`copy-anuncios.md`, sem `Ref` ou com `Ref` repetida de outra peça, sem seção em
`analise-referencias.md`, ID duplicado ou fora do padrão. Exit ≠ 0 → não é arte final.

O gate compara rótulo, não pixel — então ele **não** prova que a leva é diversa. Ele
imprime o quadro da leva (famílias tipográficas e cores dominantes lidas dos SVGs) e
avisa quando um eixo colapsa num valor só; a decisão é sua na trava 2. Ali, olhar
**as dez juntas** perguntando *"isso parece um anúncio ou dez?"* — não peça contra
peça caçando clone literal, que é o método que já deixou passar uma leva achatada.

Saída em `.offer/<oferta>/briefing/ads/`. Ao terminar, listar os 10 IDs com hook +
status (aprovado / regerar), **agrupados por leva e na ordem 1→5**, e parar.
