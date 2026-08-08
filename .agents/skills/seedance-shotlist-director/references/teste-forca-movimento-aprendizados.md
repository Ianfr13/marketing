# Aprendizados de campo — teste real "Protocolo Força e Movimento" (2026-08-07)

Primeiro run de produção do pipeline: webinar com avatar Paulo, 135 boards gerados pelo
shotlist.py, 15 primeiros despachados no Higgsfield Cinema Studio via Codex (navegador).
Fonte primária: `/root/marketing/tmp/TESTE/seedance-forca-movimento-cinema-studio-checkpoint.md`
(estado bruto da sessão) e `/root/marketing/tmp/TESTE/seedance-forca-movimento/` (projeto).
Tudo abaixo é `field-verified` — observado na interface real, prevalece sobre pesquisa.

## O que o teste CONFIRMOU

- **Cinema Studio roda Seedance 2.5 com 25s, 16:9, 720p, áudio On, Unlimited** — configuração
  aceita no envio do board 1A. O teto de 12s era só do CS 2.0; o validador que FAILa >12s em
  `surface: cinema-studio` está ERRADO e precisa cair.
- Nano Banana Pro gera os assets DENTRO do projeto do Cinema Studio (aba `Image`, 16:9, 2K,
  Unlimited) e o seletor de assets do projeto anexa os masters como `Image 1`/`Image 2`.
- Dois masters (personagem + cenário) seguraram um webinar inteiro de boards quase iguais.

## O que o teste DERRUBOU (erro → causa → correção)

1. **"Save to Elements" não é o fluxo.** `Create Element` abre cadastro por UPLOAD. O fluxo real:
   gerar a imagem na aba `Image` do projeto e reutilizá-la pelo seletor de assets do projeto.
   → Runbook: trocar ação "Save to Elements" por "gerar na aba Image do projeto + reutilizar
   pelo seletor"; Elements só quando houver arquivo local para subir.
2. **Um frame derivado por board é desperdício.** Os boards do webinar são visualmente quase
   iguais; a regra de campo é: só criar asset novo quando há mudança visual MATERIAL (pose em
   pé, cenário, figurino, personagem, objeto, enquadramento que o movimento do vídeo não
   resolve). → Schema: boards herdam os masters por padrão (`reuse: master`), `derived` vira
   opt-in por mudança material. Os prompts precisam parar de referenciar `frame_*`/`Image 3`/
   `NEEDS_REFERENCE` quando só há 2 anexos reais.
3. **`Check eligibility` é etapa OBRIGATÓRIA** antes do primeiro vídeo: validar os masters uma
   única vez em `Image Generations > Check eligibility`; clicar Generate antes disso só
   produz erro de IP e não cria job. → Runbook: passo explícito de eligibility (1x por
   projeto), antes do primeiro board.
4. **NSFW false positive com `Credits refunded`**: não reenviar igual. Um retry único com trava
   de conteúdo benigno no prompt; se repetir, marcar `failed` e seguir. → Runbook/accept.
5. **Unlimited = 1 job por vez** (regra do plano, não lentidão); modo crédito = concorrência
   real, mas custa. → Runbook declara os dois modos; não simular concorrência com 8 abas.
6. **Uma aba persistente, ações pequenas.** Abrir 8 abas pra "concorrência" estoura timeout e
   hidratação do editor é lenta. Screenshot é pesado; preferir checagens por atributo
   (`aria-checked`, texto visível). → runbook.md, instruções do operador.
7. **O editor de prompt é o SEGUNDO `[role="textbox"]`** (contenteditable); o primeiro input
   acessível é a BUSCA. → runbook.md, nota de UI.
8. **A UI reidrata configuração** (duração, Unlimited): validar modelo por texto visível e
   switches por `aria-checked` IMEDIATAMENTE antes de cada clique em Generate. Geração com
   modelo diferente do pedido NÃO conta como asset oficial.
9. **Quantidade `1/4`, não `4/4`** — variações desperdiçam gerações quando o objetivo é asset
   canônico.
10. **`project-first`**: criar e nomear o projeto no Cinema Studio antes de qualquer geração;
    guardar slug/URL do projeto e nome de cada asset no estado (state.json), não só o status.
11. **Entrar no Cinema Studio pelo item de menu superior**, não por URL `/generate` direta.
12. **Aba `Image` para assets, modo Video para boards** — são modos distintos do mesmo projeto.
13. **Webinar/talking-head**: o prompt precisa manter explicitamente speech-only — sem chat,
    captions, subtitles, slides, interface ou texto na tela — e fala em português. (O board
    lia respostas de "chat" que NÃO deve aparecer; só a fala do avatar.)

## Mapa de correção (arquivo × mudança)

| Onde | Mudança | Prioridade |
|---|---|---|
| `scripts/shotlist.py` validador | REMOVER o FAIL >12s em `surface: cinema-studio` (field-verified 25s); manter nota UNVERIFIED só p/ CS 2.0 legado | P1 |
| `scripts/shotlist.py` schema | `reuse: master` como default de board (sem `derived` obrigatório); `derived` opt-in por mudança material; prompts nunca citam anexo que o board não tem | P1 |
| `scripts/shotlist.py` runbook | passo `project-first` (criar/nomear projeto, registrar slug/URL); passo `check-eligibility` único; ações de asset = "gerar na aba Image do projeto (1/4, 2K)" em vez de "Save to Elements"; modos de concorrência (Unlimited=1 job / crédito=N) ; política NSFW (1 retry com trava benigna) | P1 |
| `scripts/shotlist.py` builder | boards talking-head: bloco speech-only explícito (no chat/captions/subtitles/slides/on-screen text) + `Dialogue language: Brazilian Portuguese` quando o projeto é pt-BR | P1 |
| runbook.md (operador) | uma aba persistente; editor = 2º `[role="textbox"]`; validar modelo/switches por texto e `aria-checked` antes de cada Generate; screenshots só em falha | P2 |
| `state.json` | campos `project_url`, `asset_name_in_ui` por asset | P2 |
| `SKILL.md` | atualizar seção de surfaces (CS roda 2.5 a 25s; Elements≠fluxo de asset; Image tab do projeto) | P1 |
| `pipeline-spec.md` | refletir schema `reuse`/derived opt-in e runbook novo | P2 |

Regra de precedência: `field-verified` > `official` > `platform` > `community`. Quando um teste
real contradisser pesquisa, este arquivo ganha e a referência antiga recebe a correção.

## Fala: sotaque e ritmo (feedback do vídeo gerado — 2026-08-07)

14. **Sotaque errado na fala.** O prompt não declarava idioma/variante pela fórmula oficial.
    → Builder: todo board com fala emite a fórmula completa da spec:
    `Dialogue language: Brazilian Portuguese.` +
    `<falante> says in natural, conversational Brazilian Portuguese: {fala}` —
    com guardrail explícito `neutral Brazilian Portuguese accent — NOT European Portuguese,
    no foreign accent` (o classificador confunde; PT-PT é o erro mais comum).
15. **25s com pouca fala = entrega lenta e arrastada.** O modelo estica o texto disponível
    para preencher a duração. → Orçamento de palavras DINÂMICO por board:
    `palavras ≈ duração × ritmo (palavras/segundo)`. Bandas pt-BR (heurística de campo,
    ajustável em `meta.speech_rate_wps`):
    - `pace: slow`   → 1.8–2.4 p/s (25s ≈ 45–60 palavras)
    - `pace: normal` → 2.4–3.0 p/s (25s ≈ 60–75 palavras)  [default]
    - `pace: fast`   → 3.0–3.6 p/s (25s ≈ 75–90 palavras)
    Validador: conta as palavras dentro de `{...}` do board e FAILa fora da banda (WARN na
    margem de 10%). Builder: mapeia pace → descritor de entrega ("calm, measured delivery" /
    "natural, conversational rhythm" / "brisk, energetic delivery, no long pauses") e, em
    talking-head, adiciona "speaks continuously; no dead air" para impedir o esticamento.
16. **Duração DINÂMICA — a fala manda, o vídeo obedece.** Nada de duração fixa: se a fala
    fecha em 5s, o board é de 5s. `duration` passa a ser opcional:
    - Board com fala e sem `duration` → o builder CALCULA:
      `duration = clamp(round(palavras / ritmo_médio do pace) + 1s de respiro, 4s, 25s)`.
      Determinístico: mesmo yaml → mesma duração.
    - Fala longa demais para 25s → FAIL "divida o board" (nunca acelerar além da banda).
    - `duration` explícita continua aceita → aí vale a validação de banda do item 15.
    - Boards sem fala mantêm `duration` obrigatória (não há de onde derivar).
    - Beats ficam opcionais em board de duração automática: com `action` única o builder emite
      um take contínuo; se houver beats sem timestamps, distribui proporcionalmente na duração
      calculada (determinístico). Beats com timestamps explícitos exigem `duration` explícita.
    - Runbook/UI: a duração enviada ao Higgsfield é a calculada por board — configurar POR
      BOARD no despacho, não um valor global do projeto.
17. **Navegador: in-app browser do Codex** (field-verified — o teste rodou inteiro nele; é onde
    a sessão logada do Higgsfield persiste entre despachos). O runbook.md declara: usar o
    navegador integrado por padrão; `browser_use_external`/CDP só como fallback explícito.
    Se a sessão estiver deslogada, PARAR e avisar o humano — nunca tentar login sozinho.
18. **Prompt pt-BR talking-head V6 (field-verified, 2026-08-08) — Direct Seedance, não Cinema.**
    A/B em `/root/teste-webinario/ptbr-ab` mostrou que o wrapper mínimo em chinês com câmera
    travada e sotaque carioca leve (`v6-direct-minimal-locked-camera-no-music-1B.txt`) produz
    fala pt-BR utilizável no **Seedance 2.5 direto** (`/ai/video?model=seedance_2_5`), sem o
    boilerplate Cinema (style prefix, SPEECH, SFX only, voice over, negativos de sotaque).
    → Schema: `meta.seedance_prompt_profile: ptbr-talking-head-v6` (strict: null ou esse id).
    → Board: `surface: seedance-2.5`; `prompt_topic_zh` + `prompt_location_zh` (sem semântica
    de campanha hard-coded); exatamente 1 character + 1 location; 1 dialogue entry (sem
    whitespace nas pontas, sem chaves literais); `dialogue.character` = o character anexado.
    → Builder: artefato autoritativo = **bytes exatos do oracle, SEM LF terminal** (arquivo =
    runbook = HTML = canônico). character=Image1, location=Image2. Diálogo Unicode exato.
    → Validador: `dialogue.nfc_sha256` **obrigatório** (64 hex = SHA-256 NFC UTF-8 da linha —
    invariante pós-aprovação humana). Lint de 17 formas bare = só pré-aprovação (incompleto).
    FAIL `PTBR_DIACRITICS` se faltar hash / hash malformado / mismatch / bare de domínio.
    → Driver (espelha `submit_v6_direct.py`): URL direta → `dismiss_promo` imediato;
    clear + attach por UUID `Select {uuid}` (Image Generations; **não** Cinema
    `open_asset_panel`); enhancer = `input[name="enhancePrompt"]` + `is_checked()`;
    readback = `button[aria-label=Model|Duration|Ratio|Resolution]` (sem inventar
    valor ausente); áudio = capability fixa `native/on`; custo fail-closed via
    `generate_button_numeric_tokens` (current = max non-struck, ex. 163 / list 188);
    click pago atômico `click_generate_paid_guarded` (re-lê o mesmo botão; **não**
    `click_generate` free-only). Créditos pagos default bloqueados.

19. **Contrato anti-gasto/anti-duplicata do fluxo direto.** Antes de qualquer clique pago:
    1. confirmar `prompt_profile=ptbr-talking-head-v6` e `surface=seedance-2.5`;
    2. verificar UUIDs anexados na ordem exata character=Image1, location=Image2;
    3. reler parâmetros e o prompt completo — igualdade Unicode exata, depois de toda
       reidratação da UI;
    4. ler preço atual positivo pelo token não riscado (preço ilegível = abortar; preço
       riscado não é o custo atual);
    5. exigir `--allow-paid-credits` e cap por job;
    6. persistir `submission_unknown`, `dispatch_attempted=true`, `retryable=false` antes
       de `button.click()`; só mudar para `generating` quando o clique retornar.
    Timeout/exceção depois de armar o clique exige reconciliação no History — nunca rerun
    automático. NSFW no direct pago também para para humano; não acrescentar boilerplate nem
    fazer segunda geração paga.

20. **Becos sem saída descartados.** Não repetir:
    - Cinema Studio para fala pt-BR V6: o mesmo prompt direto venceu e no Cinema falhou;
    - wrapper longo/estruturado: V0–V5 adicionaram regras sem corrigir a superfície;
    - idioma inglês obrigatório para todo prompt: o board V6 vencedor usa wrapper chinês;
    - seletores Cinema no direct (`open_asset_panel`): a UI direta usa `Add references` →
      `Image Generations` → `Select {uuid}`;
    - só uma lista finita de palavras sem acento: não cobre `comecar`, `circulacao`, etc.;
      o hash NFC da fala aprovada é a garantia real contra perda posterior de diacríticos;
    - hash opcional, LF terminal ou teste que só procura texto-fonte: todos davam falso verde.

21. **Evidência de promoção do golden path.** O oracle 1B tem 904 bytes, sem LF terminal,
    SHA-256 `66961a6959558fbbe78a10d340e07932f113b48d8993e5b5193142aeefaec430`.
    Os quatro boards 1A/1B/1C/1D foram renderizados no direct e aprovados pelo usuário.
    A regressão local mais recente passou com `238 passed`; `git diff --check` passou.
    Os artefatos operacionais `.superpowers/` e `out/` ficam fora do commit.
