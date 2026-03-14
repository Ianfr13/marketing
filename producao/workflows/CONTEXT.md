# Pipeline de Producao — Douravita

## O Que É Essa Pasta

Quatro etapas, cada uma na sua pasta. O agente entra em uma etapa, faz o trabalho, e o output vai para a próxima.

```
01-briefs/  →  02-specs/  →  03-builds/  →  04-output/
 (o quê)       (como)        (trabalho)      (pronto)
```

---

## Roteamento de Agentes

| Sua Tarefa | Input | Carregar Também | Output | Skills Nessa Etapa |
|-----------|-------|----------------|--------|-------------------|
| Brief → Spec | Brief de `01-briefs/` | `../docs/padroes-tecnicos.md` | Spec em `02-specs/` | Web Search MCP (pesquisar referências CRO, benchmarks) |
| Spec → Build | Spec de `02-specs/` | `../docs/design-system.md`, `../docs/componentes.md`, `../docs/padroes-tecnicos.md` | Build em `03-builds/` e/ou `../src/` | `/frontend-design`, `/webapp-testing` |
| Build → Output | Build completo | A spec original (como critérios de aceite) | Entregável final em `04-output/` | `/pdf` (se gerar PDF), `/webapp-testing` (verificação final) |

---

## Detalhes por Etapa

### 01-briefs/ — O Input

Copy aprovada da copy-room, copiada aqui como ponto de partida. Um brief diz o que construir e por quê, em linguagem simples. Não é uma spec técnica.

**O brief deve conter:**
- Objetivo da peça (vender produto X, capturar lead, upsell)
- Copy aprovada (headline, body, CTA, garantia)
- Referências visuais (se existirem)
- Produto/oferta específica

**Padrão de arquivo:** `[slug].md`

---

### 02-specs/ — O Plano

Plano técnico que transforma o brief em requisitos construíveis. A spec é um **contrato** — define O QUÊ e os critérios de aceite. Não dita COMO implementar.

**O que uma spec inclui:**
- Escopo e critérios de aceite
- Abordagem técnica (alto nível)
- Seções e componentes da página
- Requisitos de mobile (obrigatório — avatar usa celular)
- Requisitos de acessibilidade
- O que "pronto" significa

**O que uma spec NÃO inclui:**
- Código de implementação
- Layouts pixel-perfeito
- Versões específicas de biblioteca (a menos que crítico)

**Padrão de arquivo:** `[slug]-spec.md`

---

### 03-builds/ — O Trabalho

Onde o código é escrito e as peças são montadas. O builder lê a spec e os docs de referência, depois tem liberdade total para implementar.

**Skills ativas aqui:**
- `/frontend-design` — para landing pages e peças web. Traz inteligência de layout, cores, tipografia, responsividade.
- `/webapp-testing` — testa o build com Playwright. Verifica que funciona em mobile.
- Web Search MCP — para buscar biblioteca ou referência no meio do build.

**Padrão de arquivo:** `[slug]/` (pasta, pois builds têm múltiplos arquivos)

**Checklist antes de mover para 04-output:**
- [ ] Funciona em mobile (375px)
- [ ] Velocidade < 3s no carregamento (mobile)
- [ ] Fonte mínima 16px (acessibilidade para 55+)
- [ ] Botões com área de toque mínima 44px
- [ ] Todos os CTAs funcionam
- [ ] Formulários testados
- [ ] Copy confere com o brief aprovado

---

### 04-output/ — O Entregável

Trabalho finalizado e verificado. Nada chega aqui sem passar os critérios de aceite da spec.

**Padrão de arquivo:** `[slug]-v[n].[ext]`

O número de versão incrementa a cada revisão. `v1` = primeiro output completo. `v2` = após primeiro feedback.

---

## Regras do Pipeline

1. **Fluxo é para frente.** Briefs → specs → builds → output. Não pule etapas.
2. **Mudanças se propagam para frente.** Brief mudou → regenerar spec. Spec mudou → rebuild.
3. **Builder tem liberdade criativa dentro dos padrões.** A spec define o contrato. O builder decide como implementar. Os docs de referência definem o piso de qualidade.
4. **Nada é entregue sem teste.** Use `/webapp-testing` ou verificação manual antes de mover para `04-output/`.
5. **Mobile first.** O avatar da Douravita usa predominantemente celular (98.8% mobile).

---

## Onde as Skills Entram no Pipeline

```
01-briefs/         02-specs/          03-builds/         04-output/
                   ┌────────────┐     ┌────────────┐     ┌──────────┐
                   │ Web Search │     │ /frontend- │     │ /pdf     │
                   │    MCP     │     │   design   │     │          │
                   │            │     │            │     │ /webapp- │
                   │            │     │ /webapp-   │     │  testing │
                   │            │     │  testing   │     │  (final) │
                   │            │     │            │     │          │
                   │            │     │ Web Search │     │          │
                   │            │     │    MCP     │     │          │
                   └────────────┘     └────────────┘     └──────────┘
```
