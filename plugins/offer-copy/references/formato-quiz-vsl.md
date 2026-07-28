# Formato Quiz → VSL (template + fluxo de trabalho)

> **Formato OPCIONAL do offer-copy.** Padrão pronto pra reusar quando a oferta pede
> um funil **quiz → VSL diagnóstica**: o lead se qualifica no quiz e a VSL cai como
> "a explicação do resultado dele". **Não** é o formato de toda oferta — é um veículo
> a mais. Exemplo-mãe: **Protocolo Músculo Vivo 55+** (`briefing/docs/vsl-musculo-vivo-*`).
>
> Herda todas as travas do plugin (`references/offer-design.md`, verdade-only,
> claim ≤ prova). A oferta continua fechando **antes** — este doc só define o veículo.

## Quando usar (e quando não)

| Usar quando | Não usar quando |
|-------------|-----------------|
| Tráfego frio; avatar se auto-diagnostica por dor/sintoma/situação | Público já *aware*, oferta simples de kit |
| Mecanismo explica "por que já falhou" (UMS com gap) | Sem mecanismo pra dramatizar |
| Vale qualificar/segmentar antes da VSL | Sem verba pra página de resultado dinâmica |

## Peças que você entrega

1. **Quiz** (5 perguntas) → slots
2. **Página de resultado** (HTML dinâmica) → enquadra a VSL como o resultado
3. **VSL curta pós-quiz** (diagnóstica, 2ª pessoa)
4. **3 leads** (teste A/B/C)
5. **Roteiro de produção** (coluna visual/motion/legenda)

---

## 1. Quiz — 5 perguntas → slots

Preencha por nicho. Cada slot **tem que** ter um lugar na VSL (§4). Slot sem callback = pergunta inútil.

| # | Pergunta (função) | Slot |
|---|-------------------|------|
| Q1 | Idade / qualificador | `{IDADE}` |
| Q2 | Onde dói / dimensão do problema → abre vilão+mecanismo | `{DOR}` |
| Q3 | Severidade / o quanto já limita | `{FORCA}` |
| Q4 | O que já tentou → fecha "por que falhou" | `{TENTOU}` |
| Q5 | Nível de consciência → profundidade da explicação + velocidade do CTA | `{CONSCIENCIA}` |

Renomeie os slots pro nicho (`{DOR}` pode virar `{REGIAO}`, `{SINTOMA}`, `{META}`…), mas
mantenha os **cinco papéis**: qualificar · nomear o problema · medir gravidade · captar
o que falhou · ler a consciência.

## 2. Página de resultado — personalização honesta

3 camadas, **sem enganar**:

1. **Página HTML dinâmica:** *"Seu resultado: sinais de {PROBLEMA} sobrecarregando `{DOR}`. Assista à explicação do seu caso."* → a VSL vira o resultado dela.
2. **VSL em linguagem diagnóstica** usando as categorias do próprio quiz (*"você marcou que sente no `{DOR}` e que a força `{FORCA}`…"*) → cai como leitura pessoal.
3. **Variantes por segmento** (ex.: por região da dor) → **só fase 2, se validar.**

> **Limite honesto (decisão-padrão): 1 VÍDEO ÚNICO primeiro.** Não prometa vídeo por
> pessoa. A personalização real mora na **página de resultado** (dinâmica) + linguagem
> diagnóstica que abraça as categorias ("seja no joelho, na coluna ou no quadril").
> Valida; **depois** produz as variantes.

## 3. VSL curta pós-quiz — estrutura (truth-only)

> **NOTA DE VERDADE (trava do offer-copy):** sob verdade-only, **saem** os blocos de
> história-persona do método longo (Background/guru · Emotional/fundo-do-poço ·
> Discovery). Eles dependem de personagem inventado → violam a trava. Aqui é **2ª pessoa
> "você"**, linguagem diagnóstica, sem guru/personagem. Prova só com fonte real na tela;
> senão, `[A CONFIRMAR]`. Ver `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`.

VSL de ~6–7 min, PAS + 4Ps + Big Offer/Close, em 7 etapas:

| Etapa | Abre loop | Fecha loop | Quiz-tie |
|-------|-----------|------------|----------|
| 0 · Lead/Callback | Loop-Mestre + teaser de prova | — | callback `{DOR}`/`{FORCA}` |
| 1 · Vilão | Mecanismo ("a causa não é onde você sente") | começa a explicar (parcial) | vilão mira o `{DOR}` marcado |
| 2 · Por que falhou | "então o que funciona?" | **por que já falhou** | usa `{TENTOU}` (fala do que ELA marcou) |
| 3 · Mecanismo + Prova ⭐ | Oferta ("existe um jeito pronto") | **mecanismo** + **prova real na tela** | diretriz/fonte do `{DOR}` |
| 4 · Big Offer | Preço (ancoragem) + garantia (teaser) | **Oferta** (revela o produto/nome) | — |
| 5 · Close | — | **preço** + **garantia** + **future pacing** → CTA | severidade `{FORCA}` no future pacing |
| 6 · FAQ | — | objeções residuais → último CTA | `{CONSCIENCIA}` calibra profundidade |

**Checagem:** nenhum loop pode ficar aberto ao terminar a etapa 6.

## 4. Mapa Quiz → VSL (onde cada slot cai)

| Pergunta | Onde entra na VSL | Como personaliza |
|----------|-------------------|------------------|
| Q1 `{IDADE}` | Callback + "nunca é tarde" | faixas mais altas recebem a prova mais forte |
| Q2 `{DOR}` | Vilão + analogia + prova | vilão mira a região marcada; cita a diretriz/fonte daquela região |
| Q3 `{FORCA}` | Severidade + future pacing | "já evito tarefas" → future pacing negativo mais forte |
| Q4 `{TENTOU}` | Etapa 2 "por que já falhou" | fala exatamente do que ELA marcou |
| Q5 `{CONSCIENCIA}` | Profundidade da explicação | "não sabia" → educa mais; "quero começar" → acelera pro CTA |

## 5. Leads — 3 variações de teste

Regra (ver `${CLAUDE_PLUGIN_ROOT}/skills/advertorial-copy/references/variacoes-de-lead.md`):
varia **UM eixo por lead** — corpo, oferta, CTA e garantia ficam **constantes**.
Sugestão: **A→B testa o hook** (mesma emoção), **A→C testa a emoção**.

Cada lead precisa: começar **na ação** (não intro de narrador) · ter **reação física** ·
**esconder a solução** (produto só no reveal) · **callback honesto do quiz** · **fechar com gancho** pro mecanismo.

## Motor de loops (a régua linha-a-linha)

Toda linha **abre** ou **fecha** um loop — se não faz nem um nem outro, corta (rastreabilidade:
nada de enrolação). Callback do quiz onde o mapa (§4) manda. Todo claim factual: **fonte real
+ hedge** ("pode ajudar a", "contribui pra") — nunca "reverte/cura". Aterrissa cada ideia na
realidade dela (cena concreta do dia a dia, não abstração).

---

## Skills por etapa

Os skills do plugin **auto-disparam** pela `description`; esta tabela é o mapa explícito
deste formato (namespace `offer-copy:*`):

| Etapa | Skill | Papel |
|-------|-------|-------|
| Research + design da oferta + brief | `offer-research` | fecha a oferta **antes** do veículo |
| Referência de mercado | `classic-sales-letters` · `swipeflow` | estrutura de venda + VSL saturada/gap |
| Escrever quiz, leads e VSL curta | `vsl-copywriting` | roteiro linha-a-linha |
| Narrativa / fala da VSL | `storytelling` | talking-head, sem persona inventada |
| Variações de lead | `advertorial-copy` (ref `variacoes-de-lead.md`) | regra de 1 eixo por lead |
| Human Pass (fim de cada bloco) | `anti-ai-writing` → `humanizer` → `dumbify` | anti-slop + voz 55+ |
| Render comentável dos blocos | `visual-review` | página pra o humano comentar/travar |

## Ordem de escrita (blocos travados)

1. **Quiz + página de resultado** — trava os slots `{...}` que a VSL chama (sem isso os callbacks ficam no ar)
2. **Leads** — as 3 variações em fala final (corpo constante)
3. **Corpo (etapas 1→6)** — blueprint linha-a-linha em fala final, etapa por etapa
4. **Human Pass** — `${CLAUDE_PLUGIN_ROOT}/references/human-pass.md` (anti-ai → humanizer → dumbify 55+ → leitura em voz alta)
5. **Roteiro de produção** — coluna visual/motion/legenda por linha, pronto pro editor

**Cadência:** escreve em **blocos**, renderiza cada um em página comentável (skill
`visual-review`), o humano comenta, ajusta, **trava**. Não empilhar 2 blocos sem travar o anterior.
Blocos: (1) Quiz+resultado · (2) Leads · (3) Etapas 1–3 · (4) Etapas 4–6.

## Checklist "pronto pra teste"

- [ ] 5 perguntas, cada slot com callback na VSL (§4)
- [ ] Página de resultado dinâmica + limite honesto (1 vídeo único primeiro)
- [ ] VSL em 2ª pessoa, sem persona/guru inventado
- [ ] Todo loop aberto tem onde fechar; nenhum aberto no fim
- [ ] Todo claim tem fonte real + hedge; sem "reverte/cura"; senão `[A CONFIRMAR]`
- [ ] 3 leads variando 1 eixo; corpo/oferta/CTA constantes
- [ ] Human Pass aplicado; lê em voz alta sem travar

## Exemplo-mãe

**Protocolo Músculo Vivo 55+** (creatina · dor/força): quiz de 5 perguntas →
`{IDADE}{DOR}{FORCA}{TENTOU}{CONSCIENCIA}`, VSL curta diagnóstica, 3 leads.
Artefatos: `briefing/docs/vsl-musculo-vivo-{estrategia,leads,plano-de-escrita,roteiro-linha-a-linha}.md`.
