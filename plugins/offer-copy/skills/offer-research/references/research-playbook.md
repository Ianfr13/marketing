# Research playbook — clássicos primeiro

## 1. Auth / tools

| Fonte | Check |
|-------|--------|
| Clássicos | Firecrawl ok; ler `classic-sales-letters` |
| SwipeFlow | `search_tool swipeflow` + token se MCP |

## 2. Clássicos (default path)

```bash
# Discover
firecrawl search "Gary Halbert Coat of Arms sales letter" --limit 5 -o .firecrawl/classic-swipes/s1.json --json
firecrawl search "Eugene Schwartz Boardroom sales letter" --limit 5 -o .firecrawl/classic-swipes/s2.json --json

# Hubs
firecrawl scrape "https://swiped.co/classics/" -o .firecrawl/classic-swipes/classics-hub.md
firecrawl scrape "https://swiped.co/person/gary-halbert/" -o .firecrawl/classic-swipes/halbert.md

# Pieces from classic-index.md
firecrawl scrape "https://swiped.co/file/coat-of-arms-letter-by-gary-halbert/" -o .firecrawl/classic-swipes/coa.md
```

Shortlist mínimo recomendado para nutra/info:

1. Coat of Arms (Halbert) — lead pessoal / 1-page  
2. Boardroom Schwartz — multipage / fascinations  
3. Caples “They Laughed…” — story proof  
4. 1–2 do índice alinhados ao nicho (health/money)

## 3. Keywords SwipeFlow (se usar)

| Nicho | Query |
|-------|--------|
| dor articular | `artrose` |
| creatina | `creatina` |
| diabetes | `diabetes` |

## 4. Tabelas de extração

**Clássico**

| título | autor | lead type | prova | oferta | stealable |

**VSL moderna**

| id | hook | UMP | UMS | CTA |

## 5. Decisão de mecanismo

```
Clássicos → como se VENDE a ideia (estrutura)
Mercado atual (SwipeFlow) → qual CAUSA/mecanismo está saturando
→ escolher UMP/UMS que o clássico ensina a dramatizar
```

## 6. Design da oferta (depois do research, antes do handoff)

Ver `${CLAUDE_PLUGIN_ROOT}/references/offer-design.md`.

- [ ] Value Equation (4 termos + 2 frases)  
- [ ] Stack core + 3–5 bônus nomeados  
- [ ] Garantia em texto humano  
- [ ] Preço + reason-why + ancoragem  
- [ ] Nome da oferta  

## 7. Handoff

- [ ] Gate de oferta fechado  
- [ ] Seção “Padrões dos clássicos” no brief  
- [ ] Sources com URL  
- [ ] Lead type escolhido  
- [ ] Mecanismo + **deal** confirmáveis com o usuário  
