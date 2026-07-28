# .offer/ — workspace da oferta

Esta pasta é o **workspace do plugin offer-copy**. **Tudo** que o plugin produz
mora aqui. Fora daqui o plugin não escreve nada (a não ser ler inputs do projeto).

Gerada por `/offer-init`. Se sumir, rode `/offer-init` de novo.

## Uma pasta por oferta

Cada oferta mora na **própria pasta** dentro de `.offer/` — várias convivem sem se
misturar:

```
.offer/
  README.md                 esta orientação (global)
  <oferta>/                 uma pasta por oferta (slug do nome)
    briefing/  rascunhos/  aprovadas/
  nova-oferta/              slug provisório enquanto o nome não fechou
```

Sem nome ainda → a pasta nasce como `nova-oferta/`. Quando o nome da oferta é
decidido (no research), **renomeia a pasta**: `mv .offer/nova-oferta .offer/<nome>`
(não recria — preserva o que já foi escrito).

**Todo path `.offer/briefing/…`, `.offer/rascunhos/…`, `.offer/aprovadas/…` deste
doc é relativo à pasta da oferta ativa** — ou seja, `.offer/<oferta>/briefing/…`.

## Onde fica cada coisa (dentro da pasta da oferta)

| Pasta | O que guarda | Quem escreve |
|-------|--------------|--------------|
| `.offer/briefing/` | **research + brief** (fonte da verdade da oferta): checklist, VoC do YouTube, swipe de ofertas que você viu, personas × ângulos, brief final | `/offer-research` |
| `.offer/rascunhos/` | **peças em produção**: VSL e advertorial em rascunho/revisão | `/vsl` · `/advertorial` |
| `.offer/aprovadas/` | **peças aprovadas por você** (versão final, pronta pra veicular) | você move pra cá após aprovar |

### Nomes de arquivo (padrão — não inventar outro)

```
.offer/briefing/oferta-[produto]-checklist.md          intake inicial
.offer/briefing/voz-do-cliente-[nicho].md              VoC (comentários YouTube)
.offer/briefing/swipe-oferta-[nome].md                 teardown de oferta que você viu
.offer/briefing/oferta-[produto]-personas-angulos.md   personas × ângulos
.offer/briefing/oferta-[produto]-[angulo]-brief.md     brief com a oferta desenhada
.offer/briefing/ads/                                   anúncios de teste: selecao-referencias.html · plano-criativos-[produto].md · anuncio-[ID].md · gen/[ID].png
.offer/rascunhos/[produto]-vsl-rascunho.md             VSL em produção
.offer/rascunhos/[produto]-advertorial-rascunho.md     advertorial em produção
.offer/aprovadas/[produto]-[peça]-final.md             peça aprovada
```

## Fluxo (offer-first) — a ordem não muda

```
/offer-research   → checklist → VoC → (swipe opcional) → clássicos/SwipeFlow
                  → persona + ângulo → design da oferta → brief → confirmação humana
/vsl | /advertorial → escreve o veículo → Human Pass automático → salva em rascunhos/
(você aprova)       → move a peça pra aprovadas/
/human-pass         → reaplica os filtros humanos num texto já escrito
```

## Regras (pra não sair fazendo coisa aleatória)

1. **Nada de peça sem oferta fechada.** Sem Value Equation + stack + garantia +
   nome no brief, `/vsl` e `/advertorial` **não começam**.
2. **Tudo dentro de `.offer/`.** Não espalhar arquivo de oferta pela raiz do repo.
3. **Verdade com fonte.** Zero depoimento/estudo/número/escassez inventado. Todo
   claim com fonte real ou `[A CONFIRMAR]`.
4. **Framing de vitalidade.** Vende benefício/aspiração; nunca "idoso/velho/incapaz".
5. **Palavras banidas:** idoso, terceira idade, velhice, milagre, cura.
6. **Claim ≤ prova** · um desejo + um mecanismo por peça · escassez só se real.
7. **Secrets nunca** em doc, log ou brief (token de MCP, chave de API).

## Comandos

| Comando | O que faz |
|---------|-----------|
| `/offer-init` | Cria/repara `.offer/` e carrega a orientação. Rodar 1x por oferta. |
| `/offer-research` | Research + design da oferta + brief. **1º passo sempre.** |
| `/vsl` | Escreve VSL (só com brief + oferta confirmados). |
| `/advertorial` | Escreve advertorial (só com brief + oferta confirmados). |
| `/human-pass` | Reaplica os filtros humanos num texto já escrito. |

## Inputs do projeto (leitura, ficam fora de `.offer/`)

Se existirem, o plugin lê `briefing/docs/voz.md`, `avatar.md`, `objecoes.md` (tom
e regras da marca). Pode também colocar cópias em `.offer/briefing/` se quiser
versão dedicada a esta oferta.

## Referências do plugin — abra sob demanda (não grepe às cegas)

Não pré-carregue tudo. Abra **o arquivo certo no passo certo**. Tudo em
`${CLAUDE_PLUGIN_ROOT}/`. Se precisar buscar, use os context-mode sources
`offer-copy-*` (ver README do plugin) — **nunca** saia varrendo o repo.

| Quando (passo) | Abra |
|----------------|------|
| Intake / começar | `skills/offer-research/assets/checklist-inicial.md` |
| Puxar VoC real (avatar) | `skills/offer-research/references/voz-do-cliente-youtube.md` |
| Oferta que o usuário viu | `skills/offer-research/references/oferta-scrap.md` |
| Cartas clássicas DR | `skills/classic-sales-letters/references/classic-index.md` |
| Persona + ângulo (método) | `skills/offer-research/references/persona-angulo.md` |
| Persona + ângulo (formato do doc) | `skills/offer-research/assets/personas-angulos-template.md` |
| Desenhar a oferta (gate) | `references/offer-design.md` |
| Afiar a promessa (moldes + teste de força) | `references/construcao-de-promessa.md` |
| Teoria (Hormozi/Schwartz/Great Leads) | `skills/offer-research/references/biblioteca-livros-copy.md` |
| Montar o brief | `skills/offer-research/assets/offer-brief-template.md` |
| Estruturar página de vendas (blocos) | `references/estrutura-pagina-vendas.md` |
| Estruturar um quiz (funil diagnóstico→oferta) | `skills/offer-research/references/estrutura-quiz.md` (exemplo real: `exemplo-quiz-durinha.md`) |
| Montar o quiz em HTML (template pronto) | `references/template-quiz.html` |
| Plano de 10 criativos estáticos (mídia) | `skills/offer-research/references/plano-criativos-estaticos.md` |
| Passo a passo do research | `skills/offer-research/references/research-playbook.md` |
| Escrever VSL | skill `vsl-copywriting` |
| Escrever advertorial | skill `advertorial-copy` |
| Humanizar o texto | `references/human-pass.md` |
| Formato quiz→VSL (opcional) | `references/formato-quiz-vsl.md` |

## Orientação completa do plugin

`${CLAUDE_PLUGIN_ROOT}/README.md` · gate: `references/offer-design.md` ·
Human Pass: `references/human-pass.md`.
