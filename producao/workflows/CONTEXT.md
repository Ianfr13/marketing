# Pipeline de Producao — Douravita

Last updated: 2026-03-22

## O Que É Essa Pasta

Quatro etapas, cada uma na sua pasta. O agente entra em uma etapa, faz o trabalho, e o output vai para a próxima.

```
01-briefs/  →  02-specs/  →  03-builds/  →  04-output/
 (o quê)       (como)        (trabalho)      (pronto)
```

---

## Workflow

| Quero... | Rodar | Input | Output |
|----------|-------|-------|--------|
| Brief → Spec | Manual | Brief de `01-briefs/` + `../docs/padroes-tecnicos.md` | Spec em `02-specs/` |
| Spec → Build | Manual | Spec + `../docs/design-system.md` + `../docs/componentes.md` | Build em `03-builds/` e/ou `../src/` |
| Build → Output | Manual | Build + spec (critérios de aceite) | Entregável em `04-output/` |

---

## Detalhes por Etapa

### 01-briefs/ — O Input

Copy aprovada da briefing, copiada aqui como ponto de partida. Um brief diz o que construir e por quê, em linguagem simples. Não é uma spec técnica.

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

**Padrão de arquivo:** `[slug]-spec.md`

---

### 03-builds/ — O Trabalho

Onde o código é escrito e as peças são montadas. O builder lê a spec e os docs de referência, depois tem liberdade total para implementar.

**Checklist antes de mover para 04-output:**
- [ ] Funciona em mobile (375px)
- [ ] Velocidade < 3s no carregamento (mobile)
- [ ] Fonte mínima 16px (acessibilidade para 55+)
- [ ] Botões com área de toque mínima 44px
- [ ] Todos os CTAs funcionam
- [ ] Formulários testados
- [ ] Copy confere com o brief aprovado

**Padrão de arquivo:** `[slug]/` (pasta, pois builds têm múltiplos arquivos)

---

### 04-output/ — O Entregável

Trabalho finalizado e verificado. Nada chega aqui sem passar os critérios de aceite da spec.

**Padrão de arquivo:** `[slug]-v[n].[ext]`

O número de versão incrementa a cada revisão. `v1` = primeiro output completo. `v2` = após primeiro feedback.

---

## Regras do Pipeline

1. **Fluxo é para frente.** Briefs → specs → builds → output. Não pule etapas.
2. **Mudanças se propagam para frente.** Brief mudou → regenerar spec. Spec mudou → rebuild.
3. **Builder tem liberdade criativa dentro dos padrões.** A spec define o contrato. O builder decide como implementar.
4. **Nada é entregue sem teste.** Verificação manual ou Playwright antes de mover para `04-output/`.
5. **Mobile first.** O avatar da Douravita usa predominantemente celular.
