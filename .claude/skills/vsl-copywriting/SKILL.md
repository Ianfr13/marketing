---
name: vsl-copywriting
description: Criar Video Sales Letters (VSL) e copy de vendas de alta conversao usando o Metodo Derick para Big Offers.
---

# VSL Copywriting

Criar VSLs de alta conversao usando o Metodo Derick e frameworks profissionais.

## Filosofia Central

> "Toda compra nasce de um sentimento chamado esperanca. Para criar esperanca, convenca que sua solucao e a unica que pode satisfazer o desejo."

**Objetivo:** Criar percepcao de "Big Offer" - onde o cliente sente que esta tirando vantagem.

---

## Arquivos de Referencia

| Arquivo | Conteudo | Quando Usar |
|---------|----------|-------------|
| [metodo-derick.md](references/metodo-derick.md) | 8 blocos, Big Offer, hacks | VSL media/longa, nutra, relacionamentos |
| [frameworks.md](references/frameworks.md) | RMBC, PAS, AIDA, outros | Escolher estrutura alternativa |
| [elementos-essenciais.md](references/elementos-essenciais.md) | Hooks, gatilhos, transicoes | Melhorar elementos especificos |
| [templates.md](references/templates.md) | VSL curta/media/longa, briefing | Estrutura pronta para preencher |
| [checklist.md](references/checklist.md) | Verificacao pre-publicacao | Revisar antes de finalizar |

---

## Workflow Padrao

### Início Padrão

```
1. Ler docs de referência: briefing/docs/voz.md + avatar.md + objecoes.md
2. Confirmar com usuario: produto, mecanismo, lead, nome chiclete
3. Escolher template baseado na duracao
4. Escrever VSL
5. Revisar com checklist
```

### Se NAO Tiver Briefing

```
1. Coletar informacoes via Briefing Derick (ver templates.md)
2. Perguntar: nicho, avatar, problema, produto, preco
3. Definir: mecanismo, tipo de lead, nome chiclete
4. Escolher template e framework
5. Escrever VSL
6. Revisar com checklist
```

---

## Estrutura Rapida: 8 Blocos Derick

```
01. LEAD         → Por que assistir? (hook + promessa + fascinations)
02. BACKGROUND   → Por que confiar? (guru ou avatar transformado)
03. EMOTIONAL    → Por que voce entende? (historia + fundo do poco)
04. DISCOVERY    → Como descobriu? (viagem/pesquisa/pessoa misteriosa)
05. THESIS       → Qual a causa? O que fazer? Como? (mecanismo completo)
06. BUILD UP     → Como criou o produto? (escassez + prototipo + testes)
07. BIG OFFER    → O que leva? Quanto custa? (stack + ancoragem + preco)
08. CLOSE        → Por que agora? (garantia + 2 opcoes + CTA)
```

**Detalhes completos:** [metodo-derick.md](references/metodo-derick.md)

---

## Escolha de Framework

| Duracao | Framework | Referencia |
|---------|-----------|------------|
| 5-10 min | PAS ou Template Curto | [frameworks.md](references/frameworks.md), [templates.md](references/templates.md) |
| 15-25 min | Derick Simplificado | [metodo-derick.md](references/metodo-derick.md), [templates.md](references/templates.md) |
| 30-45 min | Derick Completo (8 blocos) | [metodo-derick.md](references/metodo-derick.md) |
| High ticket | RMBC 2.0 + Derick | [frameworks.md](references/frameworks.md) |

---

## Elementos Obrigatorios

Toda VSL deve ter:

1. **Hook** nos primeiros 5 segundos
2. **Mecanismo** explicando causa e solucao
3. **Nome chiclete** para o metodo/ingrediente
4. **Pergunta paradoxal** ("Como X consegue Y mesmo Z?")
5. **Ancoragem** antes do preco
6. **Garantia** removendo risco
7. **CTA** claro e repetido (min 3x)

**Detalhes:** [elementos-essenciais.md](references/elementos-essenciais.md)

---

## Tom de Voz

**USAR:**
- Linguagem coloquial: "ta", "pra", "ne"
- Frases curtas + longas misturadas
- Interjeicoes: "Olha so", "Sabe o que acontece?"
- Pausas naturais com "..."

**EVITAR:**
- Palavras pomposas: "transformacional", "revolucionario"
- Estruturas previsiveis: "Alem disso", "Portanto"
- Superlativos excessivos
- Tom robotico

**Teste:** Ler em voz alta. Deve soar como conversa com amigo.

---

## Execucao Automatizada

### Etapa 0: Preparacao
```bash
mkdir -p ./vsl_output
```

### Etapas 1-8: Tasks em Sequencia

Cada etapa roda como Task separada, le arquivos anteriores, salva resultado:

| Task | O que faz | Arquivo |
|------|-----------|---------|
| 1 | Briefing Derick | `01_briefing.md` |
| 2 | Lead (10 elementos) | `02_lead.md` |
| 3 | Historias (background + emotional + discovery) | `03_historias.md` |
| 4 | Marketing Thesis (3 argumentos) | `04_mecanismo.md` |
| 5 | Product Build Up | `05_product_buildup.md` |
| 6 | Big Offer (ancoragem + stack) | `06_big_offer.md` |
| 7 | Close (garantia + 2 opcoes + CTA) | `07_close.md` |
| 8 | Consolidacao Final | `VSL_FINAL.md` |

**Estrutura de tempo estimada (VSL media):**
```
[00:00-02:00] LEAD
[02:00-05:00] BACKGROUND + EMOTIONAL STORY
[05:00-07:00] DISCOVERY STORY
[07:00-12:00] MARKETING THESIS
[12:00-15:00] PRODUCT BUILD UP
[15:00-20:00] BIG OFFER
[20:00-25:00] CLOSE
```

---

## Contexto Douravita

Antes de escrever, leia:
- `briefing/docs/voz.md` — tom, regras duras da marca
- `briefing/docs/avatar.md` — quem você está escrevendo
- `briefing/docs/objecoes.md` — o que impede a conversão

### Onde Salvar

| Status | Destino | Padrão de Nome |
|--------|---------|----------------|
| Rascunho | `briefing/rascunhos/` | `[produto]-vsl-rascunho.md` |
| Em revisão | `briefing/rascunhos/` | `[produto]-vsl-revisao.md` |
| Final | `briefing/final/` | `[produto]-vsl-final.md` |

### Regras Críticas

- Tom = curiosidade, NUNCA medo
- Números sem fonte = blocker. SEMPRE cite universidade + ano
- Garantia = 30 dias (não 90)
- Nunca: "idoso", "terceira idade", "velhice"
