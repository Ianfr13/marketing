# offer-copy — Backlog de Otimização

> **STATUS: PROPOSTA — parcialmente implementado.** O **formato quiz→VSL** (esqueleto de P0-2, P0-3, P1-1, P1-4, P1-5) foi cravado como template reutilizável em `references/formato-quiz-vsl.md` (v1.7.0). O resto do backlog abaixo segue como proposta. Fonte: sessão real de criação da oferta **Protocolo Músculo Vivo 55+** (creatina · dor/força 55+) em 2026-07-23, que produziu: brief de oferta, mecanismo, funil quiz→VSL curta, roteiro linha-a-linha, 3 leads, plano de escrita.

Prioridade: **P0** (alto impacto/atrito recorrente) · **P1** (ganho claro) · **P2** (polimento).

---

## P0-1 · Gate de Verificação de Prova (camada de verdade)
**O que aconteceu:** a regra "claim ≤ prova" existe, mas não há **passo formal de verificação**. Nesta sessão precisei: (a) flagrar prova inventada nas VSLs da própria casa ("Harvard reverte", estudo sem nome, teste "AAU", personagem "Amadeu"/"Dr. Rafael"); (b) **abrir fontes primárias** (EFSA 4400, ISSN/Kreider, PMC de idosos, diretrizes de dor) antes de escrever; (c) marcar `[A CONFIRMAR]` no que não tinha asset real.
**Gap:** o fluxo trata prova como "complemento" (Step 7), não como gate.
**Proposta:** novo passo/gate **"Verificação de Prova"** em `offer-research` (antes do handoff), com asset `assets/fontes-verificadas.md` (tabela: claim → fonte primária → status ✅/⚠️/❌ → link) e regra dura: *claim não verificado não entra na copy — vira `[A CONFIRMAR]`*. Adicionar ao gate de `offer-design.md`.
**Alvo:** `skills/offer-research/SKILL.md`, `references/offer-design.md`, novo asset.

## P0-2 · Funil como decisão de primeira classe (não pular direto pro veículo)
**O que aconteceu:** o plugin vai oferta → **VSL/advertorial** direto. A gente desenhou **Anúncio → Quiz (5 perguntas) → VSL curta → checkout**. O quiz fez o trabalho pesado (qualifica + priming) e mudou como a VSL é escrita.
**Gap:** não existe passo de **desenho de funil** nem capacidade de **copy de quiz / página de resultado**.
**Proposta:** inserir passo **"Arquitetura de Funil"** entre a oferta e o veículo (opções: VSL direta · quiz→VSL · webinar · advertorial). Criar skill/ref **`quiz-copy`** (perguntas + página de resultado + mapa quiz→veículo).
**Alvo:** README fluxo, novo `skills/quiz-copy/`.

## P0-3 · Framework de VSL curta + marcar blocos Derick incompatíveis com verdade
**O que aconteceu:** `vsl-copywriting` é Derick 8 blocos (15–30 min). Precisei de **VSL curta pós-quiz (~6–7 min)** e **dropar** os blocos **Background (guru) / Emotional (fundo do poço) / Discovery** — eles dependem de **história/persona inventada**, o que viola a trava de verdade.
**Gap:** o método padrão empurra persona fabricada; não há variante curta.
**Proposta:** adicionar **framework de VSL curta** (híbrido PAS + 4Ps + Big Offer/Close) e uma nota dura no Derick: *sob verdade-only, os blocos de história-persona saem — use 2ª pessoa "você", sem personagem inventado.*
**Alvo:** `skills/vsl-copywriting/references/frameworks.md`, `metodo-derick.md` (nota de compliance).

---

## P1-1 · Motor de Loops (referência de escrita linha-a-linha)
**O que aconteceu:** montei um "motor de loops" — cada linha **abre ou fecha** um loop, com **rastreabilidade** (toda linha tem função; nada de enrolação) e mapa de loops por etapa. Foi o que deu qualidade linha-a-linha.
**Gap:** `elementos-essenciais` tem "loops de curiosidade" solto, sem a disciplina linha-a-linha.
**Proposta:** ref **`motor-de-loops.md`** (tipos de loop, timing, tracking, regra "toda linha abre/fecha, senão corta").
**Alvo:** `skills/vsl-copywriting/references/`.

## P1-2 · Guia de "nome chiclete" (com o padrão real da casa)
**O que aconteceu:** o template tem campo "nome chiclete" mas **zero HOW** — meus 1ºs nomes foram ruins ("Recarrega+Ativa"). Tive que estudar os funis reais da casa: **vilão** = metáfora concreta + faixa (*Círculo da Rigidez 50+*, *Alicerce Fraco dos 50+*); **método** = nome com número/fórmula (*Método 3P*, *Ritual dos 5 Minutos*).
**Gap:** nomear mecanismo sem guia gera nome fraco.
**Proposta:** ref **`nome-chiclete.md`** com o padrão da casa + Made-to-Stick + **anti-padrão** (par de verbos, metáfora fraca) + exemplos reais.
**Alvo:** `skills/offer-research/references/` ou `vsl-copywriting/references/`.

## P1-3 · Arquitetura de Revelação (esconder o ingrediente até a oferta)
**O que aconteceu:** decisão do Ian — **creatina revelada só no reveal (L28)**; antes é "um nutriente / combustível". Virou lead de segredo forte (loop LSec). A prova que nomeia o ingrediente (EFSA/ISSN) **migrou pro reveal**.
**Gap:** `variacoes-de-lead` fala "esconde a solução", mas não há **padrão de timing de revelação** pra VSL inteira.
**Proposta:** ref/nota **"quando revelar ingrediente/produto"** (esconder até a oferta; alinhar prova ao reveal).
**Alvo:** `skills/vsl-copywriting/references/`.

## P1-4 · Personalização por quiz (pattern honesto)
**O que aconteceu:** mapa **Q→slot→etapa** (`{DOR}{FORCA}{TENTOU}{IDADE}`) + **página de resultado dinâmica** + decisão de **1 vídeo único** (variantes por dor só na fase 2). Limite honesto documentado: não dá pra renderizar vídeo por pessoa.
**Gap:** não existe pattern de personalização pós-quiz.
**Proposta:** ref **`personalizacao-por-quiz.md`** (slots, mapa Q→veículo, página de resultado, variantes por segmento, limite honesto).
**Alvo:** novo `skills/quiz-copy/references/`.

## P1-5 · Blueprint linha-a-linha como etapa padrão
**O que aconteceu:** entre "estrutura por etapa" e "copy final" criei um **roteiro linha-a-linha anotado** (função + loop + callback + visual por linha). Facilitou revisão granular e produção.
**Gap:** o fluxo pula de estrutura direto pra copy.
**Proposta:** formalizar etapa **"blueprint linha-a-linha"** + template (por linha: função · loop · copy · quiz-tie · visual).
**Alvo:** `skills/vsl-copywriting/`, `skills/advertorial-copy/`.

---

## P2-1 · Compliance nutra 55+ consolidado
**O que aconteceu:** juntei na marra: **sem apoiar em ANVISA** (feedback anterior do Ian), **sem indignação/vilão-indústria** (risco de flag Meta saúde 55+), **hedge** ("apoia/contribui"), **disclaimer "resultados variam"**, **sem depoimento/médico/estudo inventado**, dor atribuída ao músculo (não à creatina como analgésico).
**Gap:** compliance espalhado em vários arquivos.
**Proposta:** ref única **`compliance-nutra-55.md`** (checklist consolidado).
**Alvo:** `plugins/offer-copy/references/`.

## P2-2 · Rubrica de análise de swipe (o que roubar × o que dropar)
**O que aconteceu:** ao hidratar as VSLs da casa (SwipeFlow), separei **roubar** (arquitetura, FAQ sóbrio, "custo da inação", "pote rende X meses") de **dropar** (persona/médico inventados, claim sem fonte, before/after, escassez falsa).
**Gap:** `swipeflow` extrai, mas não tem rubrica de "flag de fabricação".
**Proposta:** rubrica no brief de swipe: marcar cada elemento como *roubar / adaptar / dropar (viola verdade)*.
**Alvo:** `skills/swipeflow/`.

## P2-3 · Confirmação de verdade do produto (rótulo/composição) cedo
**O que aconteceu:** surpresa — o produto é **creatina monohidratada**, não a "fórmula de 3 aminoácidos" que as VSLs antigas vendiam. Isso muda **quais claims são verdadeiros** (EFSA aplica ou não).
**Gap:** Camada 1 do brief não força confirmar **o que está no rótulo**.
**Proposta:** campo obrigatório no brief: **composição/rótulo real confirmado** (trava claims científicos até fechar).
**Alvo:** `skills/offer-research/assets/offer-brief-template.md`.

## P2-4 · Integração do loop de revisão visual (visual-review)
**O que aconteceu:** toda a sessão rodou por **páginas comentáveis** (oferta, estratégia, roteiro linha-a-linha, plano) — comentário → "lê os comentários" → ajuste.
**Gap:** o plugin não referencia esse loop.
**Proposta:** nota no README: renderizar cada entregável (brief, roteiro, leads, plano) como página `visual-review` pra revisão humana antes de travar.
**Alvo:** `README.md`.

---

## Resumo (o que virou padrão nesta sessão e deveria virar plugin)
| # | Otimização | Prioridade | Alvo |
|---|-----------|------------|------|
| P0-1 | Gate de Verificação de Prova | P0 | offer-research + offer-design |
| P0-2 | Funil de 1ª classe + quiz-copy | P0 | README + novo skill |
| P0-3 | VSL curta + Derick truth-note | P0 | frameworks/metodo-derick |
| P1-1 | Motor de Loops | P1 | vsl ref |
| P1-2 | Nome chiclete (padrão da casa) | P1 | ref |
| P1-3 | Arquitetura de revelação | P1 | vsl ref |
| P1-4 | Personalização por quiz | P1 | quiz-copy ref |
| P1-5 | Blueprint linha-a-linha | P1 | vsl/advertorial |
| P2-1 | Compliance nutra 55+ | P2 | ref |
| P2-2 | Rubrica de swipe | P2 | swipeflow |
| P2-3 | Verdade do produto (rótulo) | P2 | brief-template |
| P2-4 | Loop visual-review | P2 | README |

**Próximo passo (quando o Ian mandar):** priorizar quais itens implementar. Nada aqui foi aplicado ainda.
