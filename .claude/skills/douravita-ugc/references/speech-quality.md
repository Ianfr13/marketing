# Qualidade de Fala — Guia Completo para UGC de Alta Performance

**Como gerar falas que soam como pessoa real e não como IA lendo um roteiro.**

> **⚠️ Atualização pós-migração Wavespeed** — Este playbook foi escrito assumindo
> 3 cortes internos por clip (estrutura Higgsfield Seedance). Na nova stack
> Wavespeed Seedance 2.0 i2v, o **default é 1 take contínuo de 15s** (Decisão 3
> em `references/specs/decisions.md`). Os conceitos de ritmo / pausa / fragmentação
> **continuam válidos** — só não há mais hard cut interno automático. Trate as
> referências a "Cut 1 / Cut 2 / Cut 3" como "abertura / meio / fechamento" do
> mesmo take contínuo. Hard cuts permanecem disponíveis mas como recurso
> opcional avançado, não default.

---

## O problema central

O Seedance 2.0 gera áudio a partir do texto do prompt. O modelo sintetiza
uma voz que lê o texto fornecido. O problema é que texto escrito e fala
natural são coisas completamente diferentes.

Texto escrito é linear, completo, gramaticalmente correto.
Fala natural é fragmentada, tem hesitações, autocorreções, ênfases
em lugares inesperados, volume que sobe e desce, pausas que não
correspondem à pontuação.

Quando você passa texto escrito para o Seedance, o modelo gera uma voz
que lê aquele texto — e leitura em voz alta soa imediatamente como robô
ou como locutor de rádio dos anos 90. Nenhum dos dois é UGC.

O objetivo deste documento é ensinar como escrever o texto do monólogo
de forma que o Seedance gere fala que soa como conversa real.

---

## Os seis elementos da fala natural

### Elemento 1 — Ritmo e Fragmentação

Fala natural não é linear. Pessoas falam em fragmentos, retomam ideias,
mudam de direção no meio da frase.

#### Como a pontuação controla o ritmo no Seedance

O Seedance interpreta pontuação como instrução de ritmo. Cada símbolo
instrui o modelo a fazer algo diferente com a voz.

```
VÍRGULA (,)
→ Pausa muito curta. A voz continua no mesmo fluxo.
→ Uso: dentro de uma ideia contínua
→ Exemplo: "Não tem cheiro, não tem gosto, dissolve completinho."
→ Resultado: fala fluida com micro-pausas naturais

PONTO FINAL (.)
→ Pausa média. A voz baixa levemente no final da frase.
→ Uso: fim de ideia completa
→ Exemplo: "Depois de 20 dias, a disposição voltou. De verdade."
→ Resultado: duas batidas distintas — afirmação + reforço

RETICÊNCIAS (...)
→ Pausa longa. A voz diminui e suspende.
→ Uso: hesitação, emoção contida, pausa dramática antes de revelação
→ Exemplo: "Eu não esperava... mas funcionou."
→ Resultado: a pausa carrega o peso emocional

TRAVESSÃO (—)
→ Corte abrupto. Inflexão de revelação. Como uma virada.
→ Uso: quando algo importante vem depois, como revelação ou contraste
→ Exemplo: "Achei que era exagero — não era."
→ Resultado: a segunda parte soa como descoberta, não como continuação

PONTO DE EXCLAMAÇÃO (!)
→ Ênfase. Volume ligeiramente maior. Energia sobe.
→ Uso: com moderação — máximo 1-2 por board ou perde o efeito
→ Exemplo: "Creatina, minha filha!"
→ Resultado: energia e afeto ao mesmo tempo

PONTO DE INTERROGAÇÃO (?)
→ Inflexão ascendente no final.
→ Uso: perguntas retóricas que criam conexão com o espectador
→ Exemplo: "Sabe aquela sensação de acordar sem energia?"
→ Resultado: o espectador responde mentalmente "sim" — cria engajamento

DOIS-PONTOS (:)
→ Pausa de expectativa. "O que vem agora é importante."
→ Uso: antes de revelar algo, antes de uma lista
→ Exemplo: "Aí minha médica falou: isso aqui está ótimo."
→ Resultado: o que vem depois dos dois-pontos recebe mais atenção
```

#### Fragmentação intencional

Frases curtas e incompletas soam mais naturais que períodos longos.

```
LONGO (parece texto):
"Depois de aproximadamente vinte dias tomando o produto diariamente,
 fui fazer uma caminhada no parque e percebi que não sentia mais
 aquela fadiga que costumava sentir anteriormente."

FRAGMENTADO (parece fala):
"Depois de uns 20 dias... fui fazer caminhada.
 Não senti aquela fadiga. Cheguei no fim do parque.
 Sem parar. Coisa que não conseguia fazia meses."

Por que o fragmentado funciona melhor:
→ Cada frase curta é uma batida
→ O espectador processa cada batida separadamente
→ Cria ritmo — como música, não como prosa
→ "Sem parar." isolado tem mais peso que dentro de uma frase longa
```

---

### Elemento 2 — Ênfase e Acento

Em fala natural, nem todas as palavras têm o mesmo peso. Certas palavras
recebem mais ênfase — volume maior, duração mais longa, pausa antes.

#### Como criar ênfase no texto

```
ISOLAMENTO (palavra ou frase curta sozinha, separada por ponto):
"Consegui ir até o fim do parque. Sem parar."
→ "Sem parar." isolado = ênfase total nessas duas palavras

REPETIÇÃO:
"Vale muito. Muito mesmo."
→ A repetição reforça e adiciona convicção

CONTRASTE:
"Antes eu mal conseguia. Agora faço quatro quilos."
→ A estrutura "antes X / agora Y" cria ênfase nos dois polos

INVERSÃO DA ORDEM NATURAL:
"Criatina — foi isso que funcionou."  em vez de  "O que funcionou foi a creatina."
→ Colocar o elemento importante no início cria ênfase imediata

PAUSA ANTES (reticências ou travessão):
"E sabe o que aconteceu? A memória... voltou."
→ A pausa antes de "voltou" faz o espectador esperar pela palavra
→ Quando chega, tem mais peso
```

#### Onde NÃO colocar ênfase

```
Evitar ênfase em:
→ Artigos (o, a, os, as, um, uma)
→ Preposições (de, para, com, em, por)
→ Verbos de ligação no meio de frase (é, está, foi, era)

Ênfase deve recair em:
→ Números específicos ("20 dias", "4 quilos", "3 centímetros")
→ Resultados ("sem parar", "voltou", "melhorou")
→ Contrastes ("antes... agora")
→ O nome do produto na primeira menção
→ A palavra que resume o benefício central
```

---

### Elemento 3 — Velocidade e Densidade

A velocidade da fala muda naturalmente dependendo do conteúdo emocional
e da importância da informação.

#### Regras de velocidade por tipo de conteúdo

```
RÁPIDO (alta energia, entusiasmo, lista de coisas):
"Falei pra minha irmã, pra minha vizinha, pra turma da hidroginástica —
 todas começaram!"
→ Frases curtas em sequência, sem pausa entre elas
→ Vírgulas em vez de pontos
→ O modelo interpreta como fala acelerada e energética

MODERADO (explicação, contexto, argumento):
"Ele explicou que depois da menopausa a gente perde massa muscular
 muito mais rápido."
→ Ritmo de conversa normal
→ Pontos finais dão pausas naturais
→ Tom informativo

LENTO (emoção, peso, revelação importante):
"Minha filha... quando você chega na menopausa... você acha que
 é o fim."
→ Reticências criam pausas longas
→ Cada fragmento respira
→ O modelo desacelera naturalmente com as pausas
```

#### Densidade de palavras por segundo — revisão técnica

```
A regra geral: ~2.3 palavras por segundo em ritmo conversacional

Mas a velocidade varia por tipo de conteúdo:

Conteúdo emocional lento:  ~1.8 palavras/segundo
→ Mais pausas, mais reticências
→ Para 15s: ~27 palavras

Conteúdo conversacional:   ~2.3 palavras/segundo
→ Ritmo natural de conversa
→ Para 15s: ~35 palavras

Conteúdo energético rápido: ~2.8 palavras/segundo
→ Menos pausas, vírgulas em vez de pontos
→ Para 15s: ~42 palavras

REGRA PRÁTICA:
→ Boards de HOOK e CLOSER: usar densidade emocional (27-32 palavras/15s)
→ Boards de MAIN e APPLY: usar densidade conversacional (33-37 palavras/15s)
→ Boards de listas e recomendações: podem ir até 40 palavras/15s

> **⚠️ Cap pós-migração Wavespeed.** Esta densidade era calibrada pra Higgsfield.
> Pra Wavespeed Seedance 2.0 i2v, o lip-sync degrada > 10s de fala contínua →
> cap **estrito 10-20 palavras por clip de 15s** (Decisão 5 Check 1 em
> `references/specs/decisions.md`). A densidade emocional virou trade-off:
> prefira **fragmentação + pausas visuais** a manter alta densidade. Os valores
> acima viram **teto histórico**, não meta.
```

---

### Elemento 4 — Marcadores de Fala Natural

Certas palavras e construções ocorrem naturalmente na fala mas raramente
na escrita. Incluir esses marcadores torna a fala gerada mais autêntica.

#### Marcadores que funcionam (quando usados com moderação)

```
MARCADORES DE PROXIMIDADE (criam relação com o espectador):
"Minha filha,"          → afeto, proximidade feminina brasileira
"Olha,"                 → "presta atenção no que vou dizer"
"Sabe?"                 → confirmação de entendimento, empatia
"Entende?"              → mesmo que acima
"Acredita?"             → incredulidade compartilhada

MARCADORES DE AUTENTICIDADE (sinalizam que é real):
"Juro."                 → ênfase de veracidade
"De verdade."           → reforço após afirmação
"Não é exagero."        → antecipação de ceticismo do espectador
"Confesso que"          → honestidade, vulnerabilidade
"Fui com desconfiança." → credibilidade por ceticismo inicial

MARCADORES DE TRANSIÇÃO ORAL (como fala realmente muda de assunto):
"E aí"                  → transição casual
"Mas olha"              → virada, contraste
"Aí sim"                → confirmação após sequência
"E sabe o que?"         → introdução de revelação
"Mas espera"            → retenção de atenção antes de ponto importante
```

#### Marcadores que DESTROEM a autenticidade

Estas construções nunca aparecem em fala natural casual — só em texto
escrito, leitura em voz alta, ou IA gerando cópia de marketing.

```
NUNCA usar:
"Este produto"           → ninguém diz "este produto" falando
"O referido suplemento"  → linguagem de documento
"Portanto"               → conclusão formal
"Sendo assim"            → linguagem escrita
"Vale ressaltar que"     → texto acadêmico
"É importante mencionar" → apresentação corporativa
"Como mencionei anteriormente" → estrutura de relatório
"Em suma"                → conclusão de redação
"Diante disso"           → texto jurídico
```

---

### Elemento 5 — Emoção na Voz

A emoção em fala natural não é descrita — é construída pelo ritmo,
pela fragmentação, pelas pausas e pela escolha de palavras.

O erro mais comum: tentar descrever a emoção em vez de construí-la.

```
ERRADO (descrever emoção):
"Ela fala emocionada sobre os resultados que teve."
→ O modelo gera uma voz "emocionada" genérica — plástica, exagerada

CERTO (construir emoção via estrutura):
"Minha filha... eu não esperava isso. Três meses. Três meses e eu
 estou aqui — de calça que não vestia fazia um ano."
→ A pausa, o número repetido, o contraste temporal — criam emoção real
```

#### Como construir cada emoção

```
SURPRESA GENUÍNA:
→ Frase curta de setup + pausa + revelação curta
→ "Fui na consulta. O médico olhou. Olhou de novo. Pediu pra refazer."
→ A repetição e as pausas criam o ritmo de quem não acredita

CONVICÇÃO:
→ Afirmações curtas em sequência, sem qualificadores
→ "Funciona. Faz diferença. Eu sei porque eu vivi."
→ Três batidas diretas — sem "eu acho", sem "parece que"

EMPATIA:
→ Segunda pessoa + pergunta retórica + pausa + identificação
→ "Você sabe como é acordar sem querer levantar da cama?
    Era o meu dia todo. Todo dia."
→ A pergunta convida o espectador. A resposta confirma.

ALEGRIA / ENTUSIASMO:
→ Frases curtas, vírgulas em vez de pontos, aceleração
→ "Falei pra minha irmã, pra minha vizinha, pra todo mundo —
    gente, que produto!"
→ A lista sem pausa + exclamação = energia contagiante

SERIEDADE / CREDIBILIDADE:
→ Sem marcadores de entusiasmo, sem exclamações
→ Números específicos, fontes nomeadas, linguagem direta
→ "Minha médica pediu o nome. Ela quis saber a marca."
→ A especificidade cria autoridade
```

---

### Elemento 6 — O Que o Seedance Faz com o Texto

Entender como o modelo processa o texto ajuda a escrever de forma
que o modelo interprete corretamente.

#### O que o Seedance faz bem

```
→ Sincroniza fala com movimento labial quando o texto é simples
→ Respeita pausas criadas por reticências e travessões
→ Gera emoção quando o contexto visual do board é claro
→ Mantém o idioma do texto fornecido
→ Distribui o texto ao longo da duração do clip de forma razoável
→ Gera som ambiente de fundo (cozinha, interior)
```

#### O que o Seedance faz mal (e como compensar)

```
PROBLEMA: Texto longo demais para a duração
→ O modelo acelera e corta frases
→ Solução: respeitar a density de 2.3 palavras/segundo ± 15%

PROBLEMA: Frase começa com palavras fracas
→ "Um produto que..." "Algo que notei foi..."
→ O modelo não sabe onde colocar a ênfase
→ Solução: começar com a palavra importante
→ "A disposição voltou." não "Algo que notei foi que a disposição voltou."

PROBLEMA: Texto com estrutura muito formal
→ O modelo gera uma voz de leitura em voz alta
→ Solução: usar fragmentação, marcadores orais, pontuação expressiva

PROBLEMA: Mesma estrutura de frase repetida
→ "Eu fiz X. Eu notei Y. Eu senti Z." três vezes seguidas
→ O modelo gera ritmo monótono
→ Solução: variar comprimento das frases e estrutura gramatical

PROBLEMA: Texto sem âncora emocional no início
→ Se os primeiros 3-4 segundos forem neutros, o modelo gera voz neutra
  para o clip inteiro — mesmo que o texto fique mais emocional depois
→ Solução: a primeira frase deve ter a emoção mais intensa do clip
```

---

## Como distribuir o texto entre os três cortes

> **⚠️ Em 1 take contínuo (default Wavespeed)**, Cut 1/2/3 viram
> **abertura / meio / fechamento** do mesmo take. A distribuição percentual
> (30%/33%/37%) continua útil como guia de quando colocar cada beat dentro
> dos 15s, só sem hard cut entre eles. Ver Decisão 3 em
> `references/specs/decisions.md`.


Cada clip tem 3 cortes. O texto do monólogo precisa ser distribuído
naturalmente entre eles — não igualmente, mas proporcionalmente ao
papel de cada corte.

### A distribuição padrão

```
Cut 1 (30% do tempo) → ~30% das palavras
  Função: abrir, estabelecer, criar atenção
  Emoção: mais alta (hook)
  Estrutura: frase mais curta, impacto rápido

Cut 2 (33% do tempo) → ~33% das palavras
  Função: desenvolver, demonstrar, aprofundar
  Emoção: focada no conteúdo
  Estrutura: pode ser um pouco mais longa, mais informativa

Cut 3 (37% do tempo) → ~37% das palavras
  Função: resolver, concluir, transicionar
  Emoção: satisfação, convite, transição para próximo board
  Estrutura: pode ter a frase mais longa do trio — é o payoff
```

### Onde quebrar o texto entre cortes

A quebra entre Cut 1 e Cut 2 deve coincidir com uma pausa natural da fala.
Nunca quebrar no meio de uma ideia.

```
RUIM (quebra no meio de ideia):
Cut 1: "Depois de 20 dias tomando eu fui"
Cut 2: "fazer caminhada e não senti a fadiga"
→ O espectador processa "eu fui" como frase incompleta

BOM (quebra em pausa natural):
Cut 1: "Depois de 20 dias tomando, fui fazer caminhada."
Cut 2: "Não senti aquela fadiga de sempre."
→ Cada corte tem sua própria ideia completa

MELHOR (quebra com impacto):
Cut 1: "Depois de 20 dias — fui fazer caminhada."
Cut 2: "Cheguei no fim do parque. Sem parar."
→ O travessão cria tensão, a pausa no corte resolve
```

---

## Os padrões de fala por target

### Mulher 20-30 anos

```
CARACTERÍSTICAS DA FALA:
→ Ritmo rápido com pausas estratégicas
→ Inglês misturado naturalmente ("nossa", "tipo", "sério")
→ Gírias que não soam forçadas
→ Perguntas retóricas frequentes
→ Autenticidade via vulnerabilidade rápida + recuperação

EXEMPLO BOM:
"Tô usando faz três meses. E olha — meu personal perguntou
 o que eu tava fazendo de diferente. Sem eu contar nada."

EXEMPLO RUIM:
"Após três meses de uso consistente, pude observar melhorias
 significativas na minha performance durante os treinos."
```

### Mulher 40-50 anos

```
CARACTERÍSTICAS DA FALA:
→ Ritmo moderado, mais pausado que 20-30
→ Mistura de lógica e emoção na mesma frase
→ Referências a contexto de vida (família, trabalho, rotina)
→ Ceticismo inicial seguido de conversão — muito credível
→ Linguagem mais completa mas não formal

EXEMPLO BOM:
"Com 45 anos eu já não acreditava muito em suplemento, sabe?
 Mas aí resolvi tentar. E confesso — fiquei surpresa."

EXEMPLO RUIM:
"Enquanto mulher de meia-idade, posso atestar que este produto
 trouxe benefícios notáveis para minha saúde e bem-estar."
```

### Mulher 60+ anos

```
CARACTERÍSTICAS DA FALA:
→ Ritmo mais pausado, frases mais completas
→ Endereçamentos diretos ("Minha filha,", "Olha,")
→ Referências específicas de vida (médico, fisioterapeuta, amigas)
→ Emoção mais presente, menos contida
→ Vocabulário evita gírias jovens mas não é formal
→ Narrativa linear — conta a história em ordem cronológica

EXEMPLO BOM:
"Minha filha, com a menopausa eu achei que era o fim, sabe?
 Que era só ladeira abaixo. Mas não é.
 Com a creatina certa e um pouquinho de exercício — o corpo responde."

EXEMPLO RUIM:
"Como mulher acima dos 60 anos em processo de menopausa,
 posso confirmar que os resultados foram altamente satisfatórios."
```

### Homem 25-35 anos (fitness)

```
CARACTERÍSTICAS DA FALA:
→ Direto, sem rodeios
→ Números e métricas específicas
→ Linguagem de academia
→ Confiança sem arrogância
→ Pouca emoção explícita — deixa os números falarem

EXEMPLO BOM:
"Tô no quarto mês. Meu bench foi de 80 pra 95.
 Não mudei nada no treino. Só adicionei a creatina."

EXEMPLO RUIM:
"Após quatro meses de uso, observei progressões significativas
 nos meus lifts principais, o que atribuo ao uso regular do produto."
```

---

## Roteiro de diagnóstico — como avaliar se a fala vai soar bem

Antes de passar o texto para o Seedance, faça este diagnóstico:

### Teste 1: Leia em voz alta

Leia o texto em voz alta, em velocidade de conversa normal.
Se você tropeçar em alguma frase — o modelo também vai tropeçar.
Reescreva até conseguir ler fluido sem pensar.

### Teste 2: Conte as pausas

Marque cada ponto de pausa natural na leitura.
Compare com onde está a pontuação.
Se a pontuação não corresponde às pausas naturais — ajustar.

```
Exemplo de diagnóstico:
Texto: "Depois de uns vinte dias tomando todos os dias eu fui fazer
        caminhada e não senti aquela fadiga de sempre."

Lendo em voz alta, pausas naturais estão em:
"Depois de uns 20 dias [pausa] fui fazer caminhada [pausa]
 e não senti aquela fadiga de sempre [pausa]."

O texto não tem pontuação nessas pausas.

Corrigido:
"Depois de uns 20 dias, fui fazer caminhada.
 Não senti aquela fadiga de sempre."
```

### Teste 3: Identifique a palavra mais importante de cada frase

Circule a palavra ou frase mais importante de cada linha.
Ela deve estar no fim da frase (posição de ênfase natural)
ou imediatamente após uma pausa (reticências, travessão).

```
Exemplo:
"Depois de 20 dias, a disposição voltou."
→ "voltou" está na posição de ênfase — correto

"A disposição voltou depois de 20 dias."
→ "20 dias" está na posição de ênfase — errado se o importante é "voltou"
```

### Teste 4: Verifique a primeira frase

A primeira frase de cada board define o tom de todo o clip.
Ela deve:
- Começar com uma palavra de alto impacto (nunca OK/Alright/So/Um)
- Ter a emoção mais alta do board
- Ser a mais curta ou ter uma pausa dramática

```
FRACA: "Então, como eu estava dizendo, a creatina realmente ajudou..."
FORTE: "Minha filha — isso aqui mudou o que eu pensava sobre meu corpo."
```

### Teste 5: Conte as frases proibidas

Fazer uma busca no texto por:
- "obcecada" / "obsessed"
- "incrível" sem qualificação específica
- "você precisa"
- "game changer"
- "mudou minha vida" (genérico, sem contexto)
- "recomendo muito"
- "dez em dez" / "100%"
- Qualquer adjetivo superlativo sem exemplo concreto

Se encontrar — substituir por descrição sensorial ou métrica específica.

---

## O prompt de áudio completo — como estruturar no Seedance

### Estrutura padrão

```
Audio: She speaks to camera, iPhone microphone audio with natural room
tone[, bracketed non-verbal sounds if K==1]: "[texto distribuído pelos 3 cortes]"
```

### Para K=1 (primeiro board) — sons não-verbais

```
Audio: She speaks to camera, iPhone microphone audio with natural room
tone. [*explosive gasp*] [*barely-contained scream*] "Minha filha,
eu preciso te contar uma coisa que mudou minha vida depois dos 65.
[Cut 2 text] [Cut 3 text]"
```

Sons disponíveis (usar máximo 3, rotacionar entre boards):
```
[*explosive gasp*]           → choque, surpresa
[*barely-contained scream*]  → entusiasmo extremo
[*hyped yelp*]               → energia alta
[*excited shriek*]           → alegria
[*small bright laugh*]       → leveza, charme
[*ooooh*]                    → descoberta
[*open-mouthed exhale*]      → alívio, satisfação
[*choke-laugh*]              → rindo de surpresa
[*incredulous scoff*]        → "não acredito"
[*explosive shocked inhale*] → choque máximo
```

### Para K>1 (boards seguintes) — sem sons, mid-thought

```
Audio: She speaks to camera, iPhone microphone audio with natural room
tone: "Não senti aquela fadiga. Cheguei no fim do parque — sem parar.
Coisa que não conseguia fazia meses."
```

Regra: o texto começa imediatamente no conteúdo.
Nunca: "Então, como eu estava dizendo...", "Voltando ao assunto...",
        "Hey, continuando...", "Como mencionei antes..."

---

## Como verificar a qualidade antes de gerar

Checklist final antes de passar o texto para o Seedance:

```
□ A primeira palavra do board não é OK/Alright/So/Yeah/Um/Well?
□ O texto tem fragmentação — frases curtas alternadas com médias?
□ A pontuação corresponde às pausas naturais de fala?
□ As palavras mais importantes estão em posição de ênfase?
□ Nenhuma frase proibida (obcecada, game changer, etc)?
□ A densidade está entre 2.0 e 2.8 palavras/segundo?
□ Há pelo menos um marcador de fala natural (sabe?, olha, minha filha)?
□ A emoção é construída pela estrutura — não descrita?
□ A quebra entre cortes acontece em pausa natural — não no meio de ideia?
□ O texto lido em voz alta flui sem tropeços?
```

Se todos os itens passam — o texto está pronto para o Seedance.

---

## Exemplo completo — texto ruim vs texto bom para o mesmo board

**Board:** APPLY, clip 5 de 15, "rotina matinal com suco"
**Target:** mulher 65+, menopausa
**Duração:** 15 segundos (~35 palavras)

### Versão ruim

```
"Eu tomo o produto pela manhã, misturado em um copo de suco de laranja.
O produto não possui sabor ou odor perceptíveis e se dissolve
completamente no líquido, sem deixar resíduo."
```

Problemas:
- "o produto" duas vezes — linguagem de bula
- "não possui sabor ou odor perceptíveis" — texto de ficha técnica
- "se dissolve completamente no líquido, sem deixar resíduo" — químico
- Sem fragmentação, sem emoção, sem marcadores orais
- 38 palavras mas parece um parágrafo inteiro

### Versão boa

```
"Tomo toda manhã — no suco de laranja.
 Não tem cheiro. Não tem gosto.
 Dissolve completinho. Não fica aquele rastro de pó no fundo —
 que eu detestava de outros suplementos."
```

Por que funciona:
- "Tomo toda manhã" → direto, primeira pessoa, fala real
- "no suco de laranja" → específico, visual
- "Não tem cheiro. Não tem gosto." → duas batidas curtas, ritmo de lista
- "Dissolve completinho" → "completinho" é marca de fala brasileira
- "aquele rastro de pó" → sensorial, reconhecível
- "que eu detestava" → emoção negativa sobre o problema anterior
- Travessão antes do contraste → cria antecipação
- 32 palavras — dentro da densidade para 15s com emoção

### Versão ainda melhor (com distribuição por corte)

```
Cut 1 (0-4.5s):
"Tomo toda manhã — no suco de laranja. Não tem cheiro. Não tem gosto."

Cut 2 (4.5-9.5s):
"Dissolve completinho. Olha — sem aquele rastro de pó no fundo do copo."

Cut 3 (9.5-15s):
"Eu detestava isso nos outros suplementos.
 Aqui? Sumiu. Como se não tivesse colocado nada."
```

Por que a distribuição funciona:
- Cut 1: apresenta o ritual (quando, como) — abertura informativa
- Cut 2: prova visual (o pó dissolve) — ação demonstrativa
- Cut 3: contraste com experiência anterior + resultado — fechamento emocional
- Cada corte tem sua própria ideia completa
- As quebras acontecem em pausas naturais

---

## Tabela de referência rápida — construção vs descrição de emoção

| Emoção | NUNCA escrever | SEMPRE construir assim |
|---|---|---|
| Surpresa | "ela fica surpresa" | Frase curta + pausa + revelação curta |
| Convicção | "ela fala com convicção" | Três afirmações diretas sem qualificadores |
| Empatia | "ela fala com empatia" | Segunda pessoa + pergunta retórica + identificação |
| Alegria | "ela fica feliz" | Lista rápida + exclamação + vírgulas aceleradas |
| Emoção/choro | "ela fica emocionada" | Reticências + fragmentação + frase incompleta |
| Credibilidade | "ela parece credível" | Número específico + fonte nomeada + comparação |
| Urgência | "ela fala com urgência" | Imperativo suave + benefício imediato + sem rodeio |

---

*Guia de qualidade de fala — pipeline UGC*
*Baseado na execução real: DouraVita Creatina, 15 boards, maio 2026*

