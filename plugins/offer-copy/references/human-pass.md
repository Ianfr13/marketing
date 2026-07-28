# Human Pass — gate automático (offer-copy)

Passada **obrigatória e automática** em toda peça de venda escrita neste plugin.
Não pedir permissão. Não pular “porque o rascunho já ficou bom”.

## Skills do pack

| Skill | Função |
|-------|--------|
| **`anti-ai-writing`** | Filtro principal: 5 diseases, especificidade, voz (não bege) |
| **`humanizer`** | 2ª passada: padrões Wikipedia / AI-isms (delve, not X but Y, em dash spam…) |
| **`dumbify`** | Baixa carga de leitura (55+); ideias complexas, palavras simples |
| **`storytelling`** | Narrativa falada: BUT/THEREFORE, ritmo, open loops (scripts VSL) |

## Quando roda (automático)

| Etapa | Peça | Ordem obrigatória |
|-------|------|-------------------|
| Pós-escrita **VSL** | Script / monólogo | 1 `storytelling` (se blocos de história) → 2 `dumbify` (mecanismo/explicação) → 3 `anti-ai-writing` (**subset falado** no script) → 4 `humanizer` |
| Pós-escrita **advertorial** | Texto longo | 1 `dumbify` (blocos de mecanismo/ciência) → 2 `anti-ai-writing` (**full**) → 3 `humanizer` |
| Pós-**leads** alternativos | Leads A/B | `anti-ai-writing` full + `humanizer` em cada lead |
| **Hooks de anúncio** | 1–3 linhas | `anti-ai-writing` (especificidade) + `humanizer` leve |
| **Brief de oferta** | Research doc | `anti-ai-writing` leve (só seções narrativas: avatar, hooks, stealables) — **não** destroi tabelas/IDs/fontes |
| Classic swipe brief | Fichas | Opcional leve; priorizar clareza, não “voz de venda” |

## Ordem canônica (peça de venda)

```
1. Escrever rascunho (Derick / Felipe)
2. storytelling     — se há história/emotional (VSL)
3. dumbify          — se ensina mecanismo / ciência / 55+
4. anti-ai-writing  — SEMPRE (full em texto; subset em script falado)
5. humanizer        — SEMPRE na peça final entregue ao usuário
6. voz.md check     — palavras proibidas Douravita
7. Salvar rascunho
```

**Proibido entregar** VSL/advertorial ao usuário sem steps 4–5.

## Intensidade

### Texto escrito (advertorial, email, caption, LP)
- `anti-ai-writing` **full**
- `humanizer` **full**
- `dumbify` se o trecho ensina

### Script falado (VSL monólogo)
- `anti-ai-writing` **spoken subset**: especificidade, sem hollow reframe, sem significance inflation, sem thinkfluencer filler  
- **Skip** obsessão com em dash / bullets de formatação (não existem na fala)
- `storytelling` ritmo; `dumbify` no mecanismo; `humanizer` com cuidado (não deixar stilted)

### Brief / research
- Não humanizar IDs, URLs, tabelas de prova
- Humanizar só frases de hook/stealable se soarem robô

## Checklist de saída (colar no fim do arquivo ou no chat)

```
HUMAN PASS:
- [ ] storytelling (se aplicável)
- [ ] dumbify (se aplicável)
- [ ] anti-ai-writing
- [ ] humanizer
- [ ] voz.md (sem idoso/terceira idade/milagre)
- [ ] lido em voz alta (sem tropeço)
```

## Conflitos de regras

| Conflito | Resolução |
|----------|-----------|
| dumbify vs storytelling ritmo | Simplifica **palavras**, não achata comprimento de frase |
| humanizer vs tom Felipe (drama) | Drama ok; o que corta é slop genérico, não emoção |
| anti-ai “sem parallelismo” vs “Não é idade, é X” | Uma vez na peça, não em todo slide/parágrafo |
| Accurate > Clear > Specific > Voiced | Nunca “humanizar” inventando fato |

## Red flags — recomeçar o pass

- “Além disso / Portanto / No entanto” em sequência  
- “Não é X, é Y” 3+ vezes  
- Zero número/nome/cena concreta no mecanismo  
- Em dash a cada frase  
- “Delve / tapestry / landscape / pivotal / unlock / elevate”  
- Tom McKinsey em público 55+  
