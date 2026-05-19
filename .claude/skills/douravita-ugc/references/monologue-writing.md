# Processo de Escrita do Monólogo UGC

> Provider atualizado: Wavespeed Seedance 2.0 i2v — ver MIGRATION.md.

**Objetivo:** Gerar monólogos que soam como pessoa real falando sobre
um produto — não como copy de marketing lido em voz alta.

> **Constraint dura (Wavespeed Seedance 2.0):** lip-sync degrada após
> ~10s de fala contínua. Manter diálogo por clip em **5-10 palavras
> por linha × max 2 linhas por clip** (~10-20 palavras totais
> faladas). O resto do clip vira pausa natural, gesto, beat de silêncio.
> Diálogo vai inline no `prompt` no formato: `She speaks in Portuguese: "..."`.

> **Fonte canônica de naturalidade da fala:**
> [`references/speech-quality.md`](./speech-quality.md) — **MUST READ**.
> Este doc é o processo; o playbook é a referência completa.

---

## Por que o monólogo importa mais do que parece

O Wavespeed Seedance 2.0 gera o áudio a partir do texto do prompt. O modelo lê
o texto inline (`She speaks in Portuguese: "..."`) e sintetiza a voz com lip-sync.
Isso significa que cada escolha de palavra, cada vírgula, cada estrutura de frase afeta:

- O ritmo da fala (frases longas = fala contínua, frases curtas = pausas)
- A emoção percebida (vocabulário casual vs formal muda o tom completamente)
- A credibilidade (linguagem de marketing mata a autenticidade UGC)
- A sincronização com o vídeo (texto que "cabe" no clip vs texto que o modelo corta)

---

## Texto escrito vs fala natural

A diferença central que precisa virar reflexo na hora de escrever:

- **Texto escrito** é linear, completo, gramaticalmente correto. Períodos
  longos funcionam para olhos lendo em silêncio.
- **Fala natural** é fragmentada, tem hesitações, autocorreções, ênfases
  em lugares inesperados, pausas que não correspondem à pontuação
  gramatical.

Texto escrito passado ao Seedance vira **leitura em voz alta** — soa
como robô ou locutor de rádio. O objetivo é o modelo sintetizar
**conversa**, não **leitura**.

Detalhamento completo em `speech-quality.md`. Os 6 elementos abaixo são
o resumo operacional para aplicar enquanto escreve.

### Elemento 1 — Ritmo e fragmentação

Quebrar uma ideia em batidas curtas isoladas cria ritmo (música) em vez
de prosa (texto). `speech-quality.md` §Elemento 1 para o playbook.

```
LONGO (parece texto):
"Depois de vinte dias tomando o produto diariamente, fui fazer
 uma caminhada e percebi que não sentia mais aquela fadiga."

FRAGMENTADO (parece fala):
"Depois de uns 20 dias — fui caminhar.
 Não senti fadiga. Cheguei no fim do parque. Sem parar."
```

"Sem parar." isolado pesa muito mais do que dentro de um período longo.

### Elemento 2 — Pontuação como instrução de ritmo no Seedance

O Seedance interpreta cada símbolo como instrução prosódica:

| Símbolo | Instrução ao Seedance | Exemplo |
|---|---|---|
| Vírgula (,) | Pausa muito curta | `"Não tem cheiro, não tem gosto."` |
| Ponto (.) | Pausa média, voz baixa | `"A disposição voltou. De verdade."` |
| Reticências (...) | Pausa longa, voz suspende | `"Eu não esperava... mas funcionou."` |
| Travessão (—) | Corte abrupto, revelação | `"Achei que era exagero — não era."` |
| Exclamação (!) | Ênfase, volume sobe | `"Creatina, minha filha!"` |
| Interrogação (?) | Inflexão ascendente | `"Sabe aquela sensação?"` |
| Dois-pontos (:) | Pausa de expectativa | `"Minha médica falou: ótimo."` |

A mesma frase com pontuação diferente vira ritmo diferente — ver
`speech-quality.md` para exemplos comparativos.

### Elemento 3 — Ênfase via posição (não via CAPS)

Ênfase em fala natural vem de:

- **Isolamento** (frase curta sozinha): `"Sem parar."`
- **Repetição**: `"Vale muito. Muito mesmo."`
- **Contraste**: `"Antes eu mal conseguia. Agora faço 4 quilos."`
- **Inversão**: `"Creatina — foi isso que funcionou."`
- **Pausa antes** (...): `"A memória... voltou."`

> **Nunca usar CAPS para forçar ênfase.** Seedance ignora e pode quebrar
> lip-sync. Ênfase = posição (fim de frase ou pós-pausa).

### Elemento 4 — Velocidade e densidade

A velocidade muda com o conteúdo (1.8-2.8 pal/s), mas o lip-sync fixa
o teto: ≤ 10s de fala contínua por clip → 10-20 palavras por clip
(ver Regra 1).

### Elemento 5 — Marcadores de fala natural

Incluir 1-2 por clip:

```
PROXIMIDADE:    "minha filha," "olha," "sabe?"
AUTENTICIDADE:  "juro." "de verdade." "confesso que"
TRANSIÇÃO:      "e aí" "mas olha" "aí sim"
```

DESTROEM autenticidade (linguagem de documento, nunca em fala):

```
"este produto" "portanto" "sendo assim"
"vale ressaltar que" "diante disso"
```

### Elemento 6 — Emoção construída, nunca descrita

```
ERRADO: "Ela fala emocionada sobre os resultados."
CERTO:  "Minha filha... eu não esperava. Três meses.
         Três meses — e eu estou aqui."
```

Receitas (resumo de `speech-quality.md` §Elemento 5):

| Emoção | Como construir |
|---|---|
| Surpresa | Frase curta + pausa + revelação curta |
| Convicção | Três afirmações diretas, sem qualificadores |
| Empatia | Segunda pessoa + pergunta retórica |
| Alegria | Lista rápida + exclamação |
| Credibilidade | Número específico + fonte nomeada |

---

## Regra 1 — Densidade de palavras por clip (Wavespeed Seedance 2.0)

> **Reconciliação com o constraint de lip-sync:** o número antigo
> (~2.3 palavras/s × duração do clip) é o ritmo natural da voz em PT-BR
> — mas o Wavespeed Seedance 2.0 perde sincronia labial após ~10s de
> fala contínua. A regra prática agora é **menos fala, mais beat**:
> priorizar duas linhas curtas com pausa entre elas.

**Regra dura por clip:**
- **5-10 palavras por linha**
- **Máximo 2 linhas por clip**
- **Total ≈ 10-20 palavras faladas** (independente da duração do clip)
- O resto do clip (~5-10s) é pausa natural, gesto, expressão

```
Referência atualizada:
  6s  →  5-8 palavras  (1 linha curta)
  10s →  8-15 palavras (1-2 linhas)
  15s → 10-20 palavras (2 linhas, com pausa)
```

**Por que respeitar essa janela:**
- Texto longo demais: lip-sync desincroniza, parece dublado.
- Texto curto demais (<5 palavras num clip de 15s): pacing fica vazio,
  parece pausa estranha sem propósito.

**Margem de tolerância:** ±2 palavras por linha. O importante é não
estourar 20 palavras totais por clip (25 para FULL_ARC em N=1).

### Total do vídeo (cálculo geral)

Para um vídeo de duração D segundos com N boards (N vem de
`calculate_pipeline(D)`): total ≈ N × 15 palavras. Exemplos:

```
D=30s, N=2:   ~30 palavras totais   (~1 parágrafo)
D=60s, N=4:   ~60 palavras totais   (~meia página)
D=120s, N=8:  ~120 palavras totais  (~1 página)
```

O monólogo cabe em pouco texto — cada clip se divide em ~5-7s falando
(1-2 linhas) + ~5-10s de beat visual (gesto, expressão evoluindo).

---

## Regra 2 — Estrutura narrativa por número de boards

O monólogo precisa ter uma progressão narrativa clara. Não é uma lista
de benefícios — é uma história com começo, meio e fim.

### O arco universal de testemunho UGC

```
HOOK     → captura atenção com emoção ou surpresa
PROBLEMA → estabelece o contexto de dor (com quem o viewer se identifica)
SOLUÇÃO  → apresenta o produto como resposta
PROVA    → evidência específica e credível do resultado
CTA      → convida à ação sem pressionar
```

> Em vocabulário canônico (Decisão 1 em `references/specs/decisions.md`),
> esses 5 estágios narrativos mapeiam para os atoms: HOOK → `HOOK`,
> PROBLEMA → `SETUP`, SOLUÇÃO → `MAIN`, PROVA → `REVEAL`+`APPLY`,
> CTA → `CLOSER`.

### Como distribuir por número de boards

**1 board (vídeo curto, ~15s) — arco comprimido em FULL_ARC:**
```
Hook + problema + solução + prova + CTA em ≤25 palavras.
Ex: "Sessenta e cinco. Achei que era o fim. Comecei isso —
     três semanas depois, voltei a caminhar."
```

**2 boards (~30s):**
```
Board 1 (HOOK+SETUP): HOOK + PROBLEMA completo
Board 2 (APPLY+CLOSER): SOLUÇÃO + PROVA + CTA
```

**4 boards (~60s):**
```
Board 1 (HOOK):    HOOK explosivo
Board 2 (REVEAL):  virada/resultado
Board 3 (APPLY):   cena cotidiana concreta
Board 4 (CLOSER):  RECOMENDAÇÃO + CTA
```

**N boards genérico (qualquer duração ≥ ~75s):**
```
arc_roles = ["HOOK"] + ["MAIN"]×(N-2) + ["CLOSER"]
com o MAIN do meio substituído por REVEAL se len(middle) ≥ 2.
```

Fonte: `calculate_pipeline()` em `references/orchestrator-spec.md`. O
mapping N → arc_roles[] é **determinístico** (Decisão 2). O LLM não
escolhe — recebe o array e cumpre.

---

## Regra 3 — Linguagem por target

### 20-30 anos

**Tom:** amigo próximo contando segredo. **Ritmo:** rápido, gírias leves.

```
Funciona:
"Gente — isso aqui mudou meu jogo na academia."
"Tô usando faz três meses. A diferença é absurda."

Não funciona: "Este produto proporcionou melhorias significativas."
```

### 40-50 anos

**Tom:** mulher experiente compartilhando. **Ritmo:** moderado, reflexivo.

```
Funciona:
"Com 45, eu já não acreditava em suplemento, sabe?"
"Mas resolvi tentar. E confesso — fiquei surpresa."

Não funciona: "hey galera, olha isso aqui!" (jovem demais)
```

### 60+ anos

**Tom:** figura materna compartilhando sabedoria prática. **Ritmo:** pausado.

```
Funciona:
"Minha filha — eu preciso te contar uma coisa."
"Com a menopausa eu achei que era o fim, sabe?"
"O corpo da gente responde — quando a gente cuida."

Não funciona: "Ei pessoal!" ou "Sou apaixonada por isso."
```

---

## Regra 4 — Primeira palavra de cada board

### Nunca usar como primeira palavra

```
OK / Okay / Alright / So / Yeah / Um / Well / Like / Wait / Hold on
Olá / Oi / Bom / Pessoal / Gente / Então / E aí / Eai
```

Essas palavras sinalizam "warmup de gravação" — o momento antes de
começar a falar de verdade. Em vídeo UGC real, o criador já está no
meio do pensamento quando o clip começa.

### O que funciona como abertura

```
Board 1 (HOOK) — começar com emoção ou afirmação direta:
"Minha filha — eu preciso te contar..."   ← endereçamento direto
"Três meses atrás eu não conseguia..."    ← contexto temporal imediato
"Sabe aquela sensação de..."              ← identificação instantânea
"Nunca pensei que ia falar sobre isso."   ← curiosidade

Boards K>1 — começar mid-thought:
"E aí foi quando eu percebi..."           ← continuidade narrativa
"O primeiro resultado que notei..."       ← progressão direta
"Mas o que me surpreendeu mesmo..."       ← virada
"Falei pra minha irmã, pra minha vizinha" ← expansão social
```

### Soft cap de "Eu"

Começar com "Eu" em **≤ 30%** das chunks (Decisão 5, Check 2). Acima
disso, todas as chunks soam egocêntricas e o vídeo perde variação
rítmica.

---

## Regra 5 — Frases proibidas (AI giveaways)

Essas frases fazem o monólogo soar gerado por IA. São as primeiras
coisas que um viewer cético vai notar.

### Proibidas sem exceção

```
"Estou obcecada com esse produto"
"Você precisa experimentar isso"
"Mudou completamente minha vida"  ← muito genérico
"É incrível" / "É inacreditável"  ← sem especificidade
"Recomendo muito" ← placeholder vazio
"Não me imagino sem" ← clichê
"Game changer" ← anglicismo de marketing
"Dez em dez" / "100%" como elogio
"Confia em mim nesse"
"Melhor produto que já usei"
```

### O que usar no lugar

Substituição sempre específica: não "incrível" — qual resultado, em
quanto tempo, comparado com o quê.

```
"O resultado foi incrível"
→ "Depois de 20 dias — fui caminhar. Sem parar."

"Estou obcecada"
→ "Já é o terceiro pote. Não fico sem."

"Mudou minha vida"
→ "Minha fisioterapeuta perguntou o que eu mudei na rotina."

"Você precisa disso"
→ "Se você está passando por isso — conversa com seu médico."
```

---

## Regra 6 — Como distribuir as linhas dentro de cada clip

Cada clip recebe **no máximo 2 linhas de diálogo**, separadas por uma
pausa natural (vírgula ou ponto). O clip é **1 take contínuo** por
default — não há hard cuts internos (Decisão 3 em
`references/specs/decisions.md`). A fala se concentra em 1-2 momentos
do clip; o resto é beat visual.

```
Para um clip de duração D segundos (constraint Wavespeed lip-sync):

Linha 1 (~5-10 palavras): abertura do beat
Linha 2 (~5-10 palavras, opcional): desenvolvimento ou punch
Total: 10-20 palavras faladas — restante é gesto, expressão, beat visual
```

Exemplo aplicado (clip de 15s):

```
Linha 1: "Sabe aquela sensação de pernas bambas?"   (7 palavras)
Linha 2: "Era o meu dia todo, minha filha."         (7 palavras)
Total: 14 palavras / 15s — dentro da janela
```

### Regra de quebra de frase

Quebre no final de uma ideia, nunca no meio. O Seedance sincroniza
melhor quando a quebra de texto coincide com uma pausa natural de fala.

```
BOM (quebra em pausa natural):
Linha 1: "Sabe aquela sensação de acordar com as pernas bambas?"
Linha 2: "Era o meu dia todo. Minha filha — todo dia."

RUIM (quebra no meio de ideia):
Linha 1: "Sabe aquela sensação de acordar com as pernas"
Linha 2: "bambas, sem disposição nenhuma? Era o meu dia todo."
```

### Pacing canônico por clip (Decisão 9)

```
0.0 – 0.5s  : olhar pra câmera, leve respiração (silent beat)
0.5 – 4.0s  : Linha 1, 5-10 palavras (≈ 3-4s de fala)
4.0 – 6.0s  : visual beat — sip, olhada pro produto (silent)
6.0 – 9.5s  : Linha 2, 5-10 palavras (≈ 3-4s de fala)
9.5 – fim   : closing beat — olhar pro produto, sorrir (silent)
```

Beats silenciosos são **feature**, não bug. Reviews autênticos de
mulher 55+ no Instagram já têm esse pacing: sip, olhada, pausa, fala
curta, pausa, fala curta. Tentar encher o clip com fala contínua dá
look de leitura de roteiro / commercial voice-over.

---

## Regra 7 — Truques práticos de pontuação

Tabela completa em Elemento 2 acima. Receitas práticas para situações
recorrentes:

```
Ritmo de conversa real:
"Fui falar com meu médico. Ele confirmou."
(duas batidas, ritmo de notícia)

Revelação:
"E sabe o que aconteceu? A memória voltou."
(pergunta retórica + resposta curta)

Intimidade:
"Minha filha — eu te juro. Não é exagero."
(endereçamento + travessão + qualificação)

Para criar urgência sem pressão:
"Se você está passando por isso... tenta. Só tenta."
(reticências = empatia, repetição = ênfase suave)
```

Detalhamento completo em `speech-quality.md` §Elemento 1.

---

## O prompt de sistema para gerar monólogo via LLM

O template canônico do system + user prompt está em
`references/prompts/monologue.md`. Este doc é o **processo de escrita**
(princípios, regras, exemplos); o `prompts/monologue.md` é o **prompt
operacional** enviado ao LLM por `steps/monologue.py`.

Checklist final antes de entregar o JSON do monólogo:

```
□ Cada clip tem 10-20 palavras totais faladas? (FULL_ARC até 25)
□ Nenhuma linha passa de 10 palavras?
□ Nenhum clip excede 2 linhas?
□ Nenhum clip começa com palavra proibida (OK/Olá/Oi/Então/Bom/...)?
□ Nenhuma frase proibida ("obcecada", "game changer", etc)?
□ Arco Hook→Problema→Solução→Prova→CTA completo na sequência de boards?
□ Linguagem corresponde ao target (faixa etária, contexto)?
□ Linhas terminam em pausa natural (vírgula, ponto, travessão)?
□ Pontuação fazendo trabalho de ritmo (não só decoração)?
□ Sem CAPS forçando ênfase — ênfase via posição ou pós-pausa?
```

---

## Exemplo — Monólogo ruim vs bom para o mesmo produto

**Produto:** Creatina DouraVita | **Target:** Mulher 65+ menopausa | **Duração:** 30s (2 boards)

### Versão ruim (marketing disfarçado de UGC)

```
Board 1:
"Olá! Hoje quero compartilhar com vocês um produto incrível que
descobri recentemente. A Creatina DouraVita mudou completamente
minha rotina de saúde e eu estou obcecada com os resultados."

Board 2:
"Recomendo muito para todas as mulheres que estão passando pela
menopausa. Os benefícios são incríveis e você precisa experimentar.
Acesse o site e garanta o seu agora!"
```

**Por que é ruim:**
- "Olá! Hoje quero compartilhar" — abertura de marketing, não UGC.
- "incrível" sem especificidade — placeholder vazio.
- "obcecada" — AI giveaway clássico.
- "você precisa experimentar" — pressão de vendas.
- "garanta o seu agora" — copy de landing page.
- Períodos longos sem fragmentação — vira leitura, não fala.
- Pontuação inerte — só gramatical, sem trabalho de ritmo.

### Versão boa (depoimento real)

```
Board 1 (HOOK+SETUP):
Linha 1: "Minha filha — com 67, eu achei que cansaço era normal."
Linha 2: "Que era assim mesmo."
Total: 14 palavras

Board 2 (APPLY+CLOSER):
Linha 1: "Depois de três semanas... voltei a caminhar. Sem parar."
Linha 2: "Conversa com seu médico — vale a pena."
Total: 15 palavras
```

**Por que é bom:**
- "Minha filha —" — endereçamento direto, travessão criando antecipação.
- "achei que era normal" — problema com que o target se identifica.
- "Que era assim mesmo." isolado — frase curta vira ênfase.
- "Depois de três semanas..." — reticências = suspense antes da revelação.
- "Sem parar." isolado — peso máximo na palavra-chave.
- "Conversa com seu médico — vale a pena." — CTA sem pressão, com responsabilidade.
- Fragmentação consistente: cada batida tem espaço pra respirar.

---

*Processo de escrita do monólogo — parte integrante do pipeline UGC*
