# Template de Log de Calibração — Pipeline UGC

**Como usar:** Copie este arquivo para cada sessão de calibração.
Nomeie como `log_YYYYMMDD_sessao_N.md` (ex: `log_20260518_sessao_1.md`).
Preencha uma entrada por geração. Nunca pule campos — campos vazios são
informação perdida.

---

## Cabeçalho de Sessão

```
Data: ____________________
Sessão nº: ____
Objetivo da sessão: ____________________
  (ex: "calibrar densidade de micro-beats em clips de 6s")
Arquivo de referência sendo testado: ____________________
  (ex: "clip_prompt_v1.2.md")
Modelo testado: ____________________
  (ex: seedance_2_0 / imagegen_2_0 / text2image_soul_v2)
Produto de referência usado: ____________________
Personagem de referência usada: ____________________
Notas de contexto: ____________________
```

---

## Template de Entrada — Por Geração

Copie este bloco para cada geração da sessão:

```markdown
---
### Geração #___

**Grupo:** ___  (ex: Grupo 3 — testando micro-beats 5+)
**Variável sendo testada:** ___
  (ex: "número de micro-beats por corte: 5 vs 3 anterior")
**Custo estimado:** ___ créditos
**Duração do clip/board:** ___s

#### Prompt usado
\```
[colar prompt completo aqui — nunca resumir]
\```

#### Resultado
- URL: ___
- Tamanho do arquivo: ___MB
- Status da API: completed / nsfw / failed / timeout

#### Scores (1 = péssimo, 5 = excelente)

Para clips de vídeo:
| Dimensão | Score | Observação |
|---|---|---|
| Movimento (parece vídeo real ou foto se movendo?) | /5 | |
| Autenticidade UGC (parece selfie real ou editorial?) | /5 | |
| Evolução de expressão entre cortes | /5 | |
| Sincronização de áudio com movimento labial | /5 | |
| Hard cuts presentes (abruptos ou suaves?) | /5 | |
| Consistência de identidade ao longo do clip | /5 | |
| **Score médio** | /5 | |

Para boards de storyboard:
| Dimensão | Score | Observação |
|---|---|---|
| Diversidade de framing (tight/mid/wide cobertos?) | /5 | |
| Diversidade de ação (3 ações físicas diferentes?) | /5 | |
| Contagem de mãos correta (máx 2, selfie=1 livre) | /5 | |
| Produto em escala realista | /5 | |
| Ângulo do produto consistente (angle lock) | /5 | |
| Ausência de texto sobreposto | /5 | |
| **Score médio** | /5 | |

Para personagem:
| Dimensão | Score | Observação |
|---|---|---|
| Autenticidade UGC (selfie real vs editorial) | /5 | |
| Textura de pele (natural vs retocada) | /5 | |
| Geometria de selfie (braço estendido, levemente torto) | /5 | |
| Expressão capturada mid-moment (não posada) | /5 | |
| Correspondência com target especificado | /5 | |
| **Score médio** | /5 | |

#### Observação qualitativa
```
O que chamou atenção nessa geração — positivo ou negativo.
Não resumir os scores — capturar o que os scores não capturam.
Ex: "O Corte 2 ficou excelente mas o Corte 3 congelou completamente
nos últimos 3 segundos. O micro-beat de 'cabeça jogada para trás'
parece ter causado um freeze. Testar sem esse beat específico."
```

#### Decisão
- [ ] Manter — esta versão do prompt vai para o arquivo de referência
- [ ] Descartar — não melhorou em relação à versão anterior
- [ ] Iterar — promissor mas precisa de ajuste (especificar qual)

#### Próxima ação
```
O que mudar na próxima geração baseado nessa observação.
Ser específico: não "ajustar o prompt" mas "remover o micro-beat
'cabeça jogada para trás' do Corte 3 e substituir por
'slow head shake with massive grin'"
```
---
```

---

## Template de Sumário de Grupo

Preencha ao final de cada grupo de 5 gerações:

```markdown
## Sumário — Grupo ___

**Gerações:** #___ a #___
**Variável testada:** ___

### Hipótese
```
O que você esperava que aconteceria ao fazer essa mudança.
Ex: "Aumentar micro-beats de 3 para 5 por corte vai aumentar
o score de movimento de ~3 para ~4+"
```

### Resultados
| Geração | Score médio | Nota |
|---|---|---|
| #___ | /5 | |
| #___ | /5 | |
| #___ | /5 | |
| #___ | /5 | |
| #___ | /5 | |
| **Média do grupo** | /5 | |

### Conclusão
```
A hipótese se confirmou? Parcialmente? Não?
O que foi aprendido que não estava na hipótese?
```

### Mudança no arquivo de referência
- [ ] Nenhuma mudança — hipótese não confirmada
- [ ] Mudança menor — ajuste de formulação (especificar)
- [ ] Mudança maior — nova seção ou regra (especificar)
- [ ] Mudança de versão — de v___ para v___

### Texto exato adicionado/alterado no arquivo de referência
```
[colar o diff — o que foi removido e o que foi adicionado]
Exemplo:
ANTES: "Include 3+ micro-behaviors per cut"
DEPOIS: "Include 5+ micro-behaviors per cut, rotating — never
repeat the same combination across the 3 cuts"
```
```

---

## Template de Comparação Entre Versões

Use quando quiser comparar duas versões do mesmo arquivo de referência
de forma sistemática — não por impressão, mas por dados.

```markdown
## Comparação v___ vs v___

**Arquivo:** ___
**Data da comparação:** ___
**N de gerações por versão:** ___ (mínimo recomendado: 10 por versão)

### O que mudou entre as versões
```
Liste as mudanças específicas — não "melhorei o prompt" mas
"adicionei a regra de within-cut motion beat obrigatório"
```

### Resultados comparativos

| Dimensão | v___ (média) | v___ (média) | Delta |
|---|---|---|---|
| Score de movimento | /5 | /5 | +/- |
| Score de autenticidade | /5 | /5 | +/- |
| [dimensão relevante] | /5 | /5 | +/- |
| **Score geral** | /5 | /5 | +/- |

### Taxa de problemas

| Problema | v___ | v___ |
|---|---|---|
| Câmera tremendo em tripod | __% | __% |
| Celular visível em selfie | __% | __% |
| Expressão idêntica nos 3 cortes | __% | __% |
| Hard cuts suaves em vez de abruptos | __% | __% |
| [problema relevante] | __% | __% |

### Veredito
- [ ] v___ é melhor — adotar como novo baseline
- [ ] Empate — manter v___ (mais simples)
- [ ] v___ é melhor em X mas pior em Y — investigar o trade-off
```

---

## Critérios de Graduação

Quando uma versão está "boa o suficiente" para avançar para a próxima fase.

### Personagem — pronta para usar em boards quando:
```
✓ 8 de 10 gerações consecutivas com score de autenticidade ≥ 4
✓ 0 de 10 com pele claramente retocada
✓ 9 de 10 com geometria de selfie correta
✓ Personagens diferentes entre si (Variety Roll funcionando)
```

### Boards — prontos para usar em clips quando:
```
✓ 8 de 10 boards com os 3 framings em bands diferentes (tight/mid/wide)
✓ 8 de 10 com 3 ações físicas diferentes nos slots
✓ Menos de 1 de 10 com problemas de contagem de mãos
✓ 9 de 10 com produto em escala realista
✓ 5 de 5 pares (board 1 + board 2) mantendo continuidade de identidade
```

### Clips — prontos para pipeline completo quando:
```
✓ 8 de 10 clips com score de movimento ≥ 4
✓ 0 de 10 com câmera tremendo em cortes tripod
✓ 0 de 10 com celular visível no frame
✓ 7 de 10 com hard cuts abruptos
✓ 7 de 10 com evolução de expressão entre os 3 cortes
✓ 7 de 10 com áudio sincronizado com movimento labial
```

### Pipeline completo — pronto para produção quando:
```
✓ 2 vídeos completos (qualquer duração) gerados sem intervenção manual
✓ NSFW rate < 15% (menos de 1 em cada 7 jobs)
✓ Consistência de identidade mantida do board 1 ao último
✓ Áudio em português em 100% dos clips
```

---

## Sistema de Nomenclatura de Arquivos

```
logs/
├── calibracao_personagem/
│   ├── log_20260518_sessao_1.md    ← primeira sessão
│   ├── log_20260518_sessao_2.md    ← mesma data, segunda sessão
│   └── log_20260520_sessao_3.md    ← dias depois
├── calibracao_boards/
│   └── log_20260519_sessao_1.md
├── calibracao_clips/
│   └── log_20260520_sessao_1.md
└── comparacoes/
    └── clip_prompt_v1.0_vs_v1.1_20260522.md
```

Regras de nomenclatura:
- Sempre incluir data (YYYYMMDD)
- Sempre incluir número de sessão do dia
- Arquivos de comparação incluem as versões comparadas
- Nunca sobrescrever — sempre criar novo arquivo

---

## Exemplo Preenchido — Geração Real

```markdown
---
### Geração #023

**Grupo:** Grupo 5 — testando within-cut motion beat
**Variável sendo testada:** Adicionar 1 within-cut motion beat por corte
vs baseline sem esse elemento
**Custo estimado:** 15 créditos (clip 15s seedance_2_0)
**Duração:** 15s

#### Prompt usado
[prompt completo — 400 palavras]

#### Resultado
- URL: https://cdn.exemplo.com/clip_023.mp4
- Tamanho: 14.2MB
- Status: completed

#### Scores
| Dimensão | Score | Observação |
|---|---|---|
| Movimento | 4/5 | Claramente melhor que #022 (score 2). Cut 1 e 2 têm movimento real. Cut 3 ainda um pouco estático |
| Autenticidade UGC | 4/5 | Parece selfie real, não editorial |
| Evolução de expressão | 3/5 | Cut 1 e 2 evoluem. Cut 3 usa mesma expressão do Cut 2 |
| Sync de áudio | 4/5 | Boa sincronia nos primeiros 10s, pequeno drift nos últimos 5s |
| Hard cuts | 5/5 | Cortes abruptos e visíveis |
| Consistência de identidade | 5/5 | Mesma pessoa do início ao fim |
| **Score médio** | 4.2/5 | |

#### Observação qualitativa
Within-cut motion beat fez diferença clara no Cut 1 e Cut 2.
O problema agora é o Cut 3 — a instrução de motion beat foi
"a slow satisfied nod" e o modelo interpretou como pose estática
de 5 segundos nodando. Precisa de um beat com mais progressão
— talvez "starts with a slow nod that builds into a full laugh
as she lands the final word".

#### Decisão
- [x] Iterar — within-cut motion beat confirmado como necessário,
  mas o tipo de beat no Cut 3 precisa de ajuste

#### Próxima ação
Manter tudo igual. Apenas trocar o within-cut motion beat do
Cut 3 de "slow satisfied nod" para "starts with a slow nod,
then a burst of laughter breaking through as she lands the
final word, head tilting back slightly"
---
```

---

*Template de log — use antes de qualquer geração de calibração*
*Versão: 1.0 — atualizar conforme novos campos forem necessários*

