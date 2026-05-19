# Tomada de Decisão — UGC DouraVita Creatina

**Projeto:** Vídeo UGC menopausa 65+ — DouraVita Creatina Monohidratada  
**Pipeline:** ugc-flow  
**Data:** 18 de maio de 2026  

---

## Por que cada decisão foi tomada — do briefing ao vídeo final

---

## 1. Por que 220 segundos virou 15 clips e não 1 vídeo longo?

**Regra técnica:** O modelo de vídeo usado (Seedance 2.0) aceita no máximo 15 segundos por clip. Não existe como gerar um único clip de 3min40s diretamente.

**Solução do pipeline:**
- 220s ÷ 15s = 14,67 → `ceil(14.67) = 15 boards`
- 14 clips de 15s + 1 clip de 10s = 220s exatos
- Cada clip é gerado de forma independente e depois todos são concatenados via ffmpeg (hard cut, sem transição)

**Por que hard cut e não fade/dissolve entre clips?**  
Clips gerados por IA já têm movimento interno. Adicionar transição de software entre dois clips com movimento cria um artefato visual — parece que o vídeo "derrete". Hard cut é o padrão UGC real: creators cortam na edição sem transição. Fisicamente é mais honesto com o formato.

---

## 2. Por que o pipeline usa boards (imagens 16:9 com 3 slots) antes de gerar o vídeo?

**Problema:** Seedance 2.0 é um modelo de vídeo condicionado por imagem. Se você passa só um prompt de texto, ele alucina a cena — cria ambientes, roupas, rosto e produto do zero e de forma inconsistente entre clips.

**Solução:** Gerar primeiro uma imagem estática que serve como "mapa narrativo" do clip — 3 frames lado a lado (16:9 total, cada slot 9:16) mostrando o início, meio e fim daquele clip. Seedance lê a imagem + o prompt e usa os dois como referência. Resultado: muito mais consistência visual, identidade da personagem preservada, produto no ângulo correto.

**Por que 3 slots por board e não 1?**  
Um único frame estático condicionaria Seedance a replicar aquela pose sem movimento. Três frames em sequência ensinam o modelo que há movimento, progressão narrativa, variação de enquadramento. O resultado é um clip com cortes internos que parece editado, não uma imagem se movendo.

---

## 3. Por que a personagem foi gerada por IA e não foi pedido foto do cliente?

**Regra do pipeline (Step 1.5 — character_provided):**  
O pipeline verifica se o usuário anexou foto de uma pessoa junto com o produto. Se sim, usa essa foto como personagem (`character_provided = true`). Se não, gera via Soul 2.0 (`character_provided = false`).

**Neste caso:** O cliente enviou apenas a foto do produto. Nenhuma pessoa foi anexada. Logo, personagem foi gerada via IA.

**Por que não perguntar ao cliente se quer gerar ou enviar foto?**  
O pipeline foi desenhado para não fazer esta pergunta — é uma decisão estrutural, não uma opção. Se o cliente tiver uma foto de influencer ou modelo que quer usar, basta anexar na próxima iteração e a personagem gerada por IA é descartada.

---

## 4. Por que Soul 2.0 e não outro modelo de imagem para o personagem?

Soul 2.0 (`text2image_soul_v2`) é o único modelo no pipeline que gera personagens com identidade facial consistente e realismo de criador UGC. Outros modelos (flux_2, seedream, etc.) geram imagens bonitas mas sem a textura de "pessoa real tirando selfie no iPhone" que o formato UGC exige.

O resultado de Soul 2.0 tem:
- Textura de pele com poros visíveis (não retocada)
- Geometria de selfie (câmera frontal a distância de braço)
- Imperfeições naturais (enquadramento levemente torto, fundo desfocado naturalmente)

Tudo isso é intencional — UGC que parece produção de estúdio perde credibilidade.

---

## 5. Por que foi executado um "Variety Roll" com 8 números aleatórios antes de criar o personagem?

**Problema real:** Modelos de linguagem têm viés estatístico. Se pedido para "criar uma personagem UGC", o LLM tende a sempre escolher: jovem, loira, cabelo ondulado shoulder-length, atleticamente proporcional, maquiagem natural. Sempre a mesma personagem.

**Solução:** Antes de compor o prompt, o pipeline roda um script Python que gera 8 inteiros aleatórios via `secrets.randbelow(100)` (entropia de nível criptográfico do sistema operacional — não pseudoaleatório). Cada número mapeia para um eixo de variação:

```
roll_1 → faixa etária
roll_2 → cor do cabelo
roll_3 → comprimento/estilo do cabelo
roll_4 → tipo físico/vibe
roll_5 → característica distintiva
roll_6 → registro de maquiagem
roll_7 → etnia/leitura facial
roll_8 → registro estético do outfit
```

O roll garante que cada personagem gerada é diferente. Sem isso, todos os vídeos UGC de clientes diferentes teriam a mesma "modelo loira de 25 anos".

**Neste caso:** Os rolls deram resultados como "petite", "dimples", "fair European". O roll de faixa etária daria "early 20s" mas o cliente especificou 65+, então o override do cliente venceu o roll — regra clara: especificação do usuário sempre ganha sobre o pool de variação.

---

## 6. Por que a personagem é 65+ e não apenas "mulher mais velha"?

**Regra de negócio do brief:** O cliente especificou explicitamente "pessoa 65+ mulher". Além disso, o produto (creatina para menopausa) tem target de mulheres na faixa 50–70. Uma personagem de 45 anos seria tecnicamente mais nova que o target e quebraria a autenticidade do testemunho.

**Como isso foi traduzido no prompt:**
- Linhas de expressão visíveis ("lived-in and real")
- Textura de pele adequada para a idade, sem smoothing filter
- Cabelo branco curto natural
- Sem suavização de rugas — preservação de textura age-appropriate

**Por que preservar as rugas e não fazer parecer mais jovem?**  
UGC de saúde/suplemento para menopausa precisa de credibilidade. Uma personagem de 65+ com pele perfeitamente lisa gera desconfiança no público-alvo — "isso é fake". As marcas de idade são parte da autenticidade da mensagem.

---

## 7. Por que cozinha como cenário e não academia ou quarto?

**Regra da matriz Localização × Tier × Produto:**

| Categoria | Tier | Localização padrão |
|---|---|---|
| Protein / supplements | qualquer | Home gym ou cozinha |

O produto é creatina em pó que se mistura em líquido. A cena de preparo (colher + suco de laranja, Board 5) acontece naturalmente na cozinha. Academia seria válida para uma personagem jovem com foco em performance, mas para uma mulher de 65+ com foco em saúde e qualidade de vida pós-menopausa, a cozinha é o espaço mais autêntico e menos intimidador para o público-alvo.

**Por que cozinha moderna e não simples?**  
O produto DouraVita tem embalagem limpa, tipografia cuidadosa, posicionamento "premium/drugstore". Uma cozinha muito simples/popular colocaria o produto num contexto de massa que não reflete o posicionamento. Cozinha moderna (branca, mármore, herbs na janela) eleva levemente sem parecer fora do alcance do público-alvo.

---

## 8. Por que o outfit é blazer marinho + knit creme e não roupas de academia?

**Conflito resolvido:** Suplemento de creatina normalmente leva a pensar em outfit de academia (legging + top esportivo). Mas o cliente especificou uma personagem de 65+ falando sobre menopausa — não sobre treino.

**Decisão:** O foco da mensagem é saúde, disposição e qualidade de vida — não performance atlética. Blazer marinho estruturado + knit creme comunica uma mulher elegante, ativa na vida, que cuida de si sem precisar ser atleta. É o outfit de uma avó moderna que descobriu creatina — não de uma influencer fitness.

**Regra de modéstia aplicada:**  
Todo outfit no pipeline UGC inclui linguagem explícita de cobertura — "crew neckline, no V-cut, fully covering chest and torso". Isso existe porque os modelos de imagem (imagegen_2_0) e vídeo (Seedance 2.0) têm tendência a renderizar decotes e roupas ajustadas que podem acionar filtros NSFW no meio do pipeline, cancelando o job.

---

## 9. Por que os boards foram gerados sequencialmente (não todos em paralelo)?

**Regra de continuidade:** Cada board K>1 recebe o board K-1 como terceira referência (`@Image3`). Isso instrui o modelo a preservar identidade, cenário, iluminação e roupa do board anterior.

Se todos os 15 boards fossem gerados em paralelo usando apenas o personagem e o produto como referência, o resultado seria 15 versões de uma mulher parecida mas diferente, em ambientes parecidos mas diferentes — sem a continuidade necessária para parecer um único vídeo.

**Como foi acelerado:** Em vez de gerar 1 por vez, foram feitos dois lotes em paralelo:
- Board 1 solo → referência para o lote 1
- Boards 2–8 em paralelo (todos referenciando Board 1)
- Boards 9–15 em paralelo (todos referenciando Board 8)

**Tradeoff aceito:** Boards 9–15 não referenciam boards 2–7, apenas o 8. Isso significa que pequenas variações entre lotes são possíveis. O ganho de velocidade (3 lotes em vez de 15 sequenciais) justifica esse tradeoff para um vídeo de 220s com 15 boards.

---

## 10. Por que os clips Seedance foram gerados em dois lotes e não todos de uma vez?

**Limite técnico do plano:** O workspace tem limite de 8 jobs de vídeo concurrent. Submeter 15 clips ao mesmo tempo resultaria em 7 sendo rejeitados por rate limit.

**Estratégia:** Submeter os primeiros 8 clips assim que os boards 1–8 ficaram prontos, baixar os clips enquanto os boards 9–15 terminavam, depois submeter os clips 9–15 assim que os slots liberaram.

**Por que não esperar todos os boards terminarem para então enviar todos os clips?**  
Paralelismo real: board generation e video generation podem rodar ao mesmo tempo. Enquanto os boards 9–15 estavam sendo gerados, os clips 1–8 já estavam renderizando. Isso economizou aproximadamente 5–8 minutos no tempo total do pipeline.

---

## 11. Por que o áudio é gerado pelo próprio Seedance e não via TTS separado?

**`generate_audio: true`** instrui o Seedance 2.0 a gerar o áudio sincronizado com o vídeo — o modelo sabe qual fala vai em qual corte e sincroniza os lábios automaticamente.

**Alternativa (TTS separado + video):** Seria gerar vídeo mudo + voz via ElevenLabs/MiniMax + ffmpeg merge. Resultado mais controlado na qualidade de voz, mas dois jobs por clip, mais complexidade, e lip-sync imperfeito.

**Decisão:** Para UGC de 220s com 15 clips, `generate_audio: true` é o caminho mais eficiente. O Seedance gera movimento labial coerente com o texto fornecido no prompt de áudio.

---

## 12. Por que o monólogo foi dividido em segmentos por board?

**Regra do pipeline:** O áudio de cada clip deve conter apenas o segmento de monólogo daquele clip — não o monólogo inteiro. Se você colocar 220s de texto num clip de 15s, o modelo tenta falar tudo de uma vez, distorce a voz, corta frases.

**Regra de openers:** O primeiro board pode usar sons não-verbais no início (`[*explosive gasp*]`). Todos os boards K>1 começam mid-thought — sem "olá", "oi gente", "hoje vou mostrar". Isso simula um único take contínuo cortado em 15 segmentos, não 15 vídeos separados.

**Regra do first word:** A primeira palavra de qualquer segmento não pode ser `OK / Okay / Alright / So / Yeah / Um / Well / Like` como opener. Essas palavras soam como warmup de gravação de IA — "OK, three, two, one...". O monólogo começa direto no conteúdo.

---

## 13. Por que o vídeo final foi montado com ffmpeg e não com outro método?

**Opção mais simples e lossless:** `ffmpeg -f concat -c copy` concatena os clips sem re-encodar. Isso preserva a qualidade original dos clips (bitrate, resolução, codec) sem nenhuma perda. Re-encodar 178MB de vídeo 1080p adicionaria ~5min de processamento e introduziria compressão desnecessária.

**Por que hard cut e não crossfade?**  
Ver decisão 1 acima. TikTok/Reels têm cultura de cortes abruptos. UGC que parece editado com suavidade parece branded content — o oposto do objetivo.

---

## 14. Por que as legendas estão em processamento e não foram entregues junto?

**Problema técnico:** Burn de legendas em vídeo 1080p de 220s com ffmpeg requer re-encodar o vídeo inteiro frame a frame. No ambiente de execução disponível, esse processo demora mais de 5 minutos e o processo foi interrompido duas vezes por timeout.

**Soluções alternativas:**
1. Usar o arquivo `.srt` incluído na documentação para adicionar as legendas em qualquer editor (CapCut, Premiere, DaVinci Resolve, iMovie) — recomendado
2. Reprocessar com preset mais agressivo (`-preset ultrafast -crf 28`) em um servidor com mais capacidade
3. Usar serviço de legendagem automática (CapCut tem "auto caption" que funciona bem para português)

**O arquivo SRT já está pronto** com timecodes precisos sincronizados ao monólogo — é só importar em qualquer editor.

---

## 15. Por que o prompt de cada clip tem "INSANELY hyped creator with explosive screaming energy"?

**Regra de performance do pipeline:** O padrão de energia para UGC genérico/entusiástico é Pattern B — "sustained hyped". Isso foi formalizado depois de análise de vídeos virais: UGC que performa melhor em TikTok/Reels tem criadores com energia alta, reações exageradas (jaw drop, olhos arregalados) e linguagem corporal explosiva.

**Para o caso de 65+:** Isso foi mantido, mas calibrado — o "explosive energy" de uma mulher de 65+ é diferente do de uma de 25. O modelo interpreta a instrução dentro do contexto visual do personagem (mulher mais velha, blazer, cozinha elegante) e aplica a energia de forma coerente com a persona.

**O que isso evita:** Personagens que "sorriam para a câmera" ou "olhavam para a câmera" — expressões genéricas que resultam em vídeos estáticos e sem engajamento.

---

## 16. Regras gerais de negócio que governaram todo o pipeline

| Regra | Decisão |
|---|---|
| Produto sempre em ANGLE LOCK (apenas lado frontal visível da referência) | Impede que o modelo invente lados, rótulos, ângulos não existentes |
| Produto em escala real (~12cm) — nunca ampliado | Produto ampliado parece fake; câmera se aproxima se necessário |
| Produto nunca parcialmente visível (metade saindo da bolsa) | Ou totalmente visível, ou totalmente escondido, ou ausente |
| Máximo 1 ação de produto por corte | "Abre a tampa E mistura E bebe" num corte = alucinação de movimento |
| Tampa removida desaparece — nunca volta | Realismo físico; modelos tendem a "recolocar" tampas |
| Selfie POV = 1 mão ocupada com o celular (fora do frame) | Máx 1 objeto na mão livre; 2 objetos em selfie = terceiro braço |
| Tripod POV = celular nunca visível no frame | A câmera É o celular; não existe "ver ela segurando o celular" |
| Sem espelhos/reflexos | Evita duplicação de personagem e distorção de identidade |
| Sem pessoas extras no frame | Mantém foco no creator e produto |
| K=1 Board 1 = hook explosivo imediato | Primeiros 3 segundos determinam se o viewer continua assistindo |
| K>1 = monólogo começa mid-thought | Simula take único contínuo, não N gravações separadas |
| Outfits idênticos entre slots do mesmo board | Mudança de roupa dentro de um clip = erro de continuidade |
| Iluminação neutra fria — nunca golden hour | Golden hour = editorial/aspiracional; UGC = real/cotidiano |

---

## 17. O que foi específico para o target 65+ / menopausa

| Decisão | Justificativa |
|---|---|
| Personagem com rugas visíveis | Credibilidade com o público-alvo; "alguém como eu" |
| Tom de voz do monólogo: "minha filha" | Linguagem afetiva e matriarcal — naturalidade para o target |
| Menção ao médico (Board 14) | Mulheres 50+ são mais céticas com suplementos; endosso médico aumenta confiança |
| Benefício cognitivo incluído (Board 8) | Menopausa = brain fog é real e subrepresentado; diferencial do produto |
| Equilíbrio mencionado (Board 7) | Fisioterapia = contexto real de saúde para 65+ |
| Bioimpedância (Board 10) | Linguagem médica que o target reconhece e valoriza |
| "Ladeira abaixo" (Board 11) | Medo real do target; endereçar diretamente cria conexão emocional |
| Hidroginástica (Board 12) | Atividade física típica do target — autenticidade |
| Entrega em casa (Board 13) | Target 65+ valoriza conveniência; não precisa sair para comprar |

---

*Documento gerado por Higgsfield Supercomputer*  
*Pipeline: ugc-flow | Produto: DouraVita Creatina | Target: Mulheres 65+ / Menopausa*

