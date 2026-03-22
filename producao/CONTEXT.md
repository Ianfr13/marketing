# Producao — Douravita

Last updated: 2026-03-22

## Para que serve este workspace

A oficina de construção. Copys aprovadas da briefing viram peças prontas aqui — landing pages, templates de e-mail HTML, páginas de venda, páginas de upsell. Pipeline de 4 etapas: brief → spec → build → entregável.

```
briefing (copy aprovada) → producao (construção) → canais (distribuição)
```

---

## Estrutura de Pastas

```
producao/
├── CONTEXT.md                  ← Você está aqui
├── docs/                       ← Docs de referência (carregar por tarefa)
│   ├── padroes-tecnicos.md     ← Qualidade de código, ferramentas, deploy
│   ├── componentes.md          ← Componentes reutilizáveis + pacotes
│   └── design-system.md        ← Identidade visual, layout, cores, tipografia
├── workflows/                  ← Pipeline de 4 etapas
│   ├── CONTEXT.md              ← Roteador do pipeline (LEIA ISSO para builds)
│   ├── 01-briefs/              ← O que construir (input da briefing)
│   ├── 02-specs/               ← Plano técnico (contrato para o build)
│   ├── 03-builds/              ← Build ativo
│   └── 04-output/              ← Entregáveis finalizados
└── src/                        ← Código-fonte (landing pages, templates HTML)
```

---

## Workflow

| Quero... | Rodar | Input | Output |
|----------|-------|-------|--------|
| Brief → Spec | Manual | Brief de `01-briefs/` + `docs/padroes-tecnicos.md` | `02-specs/[slug]-spec.md` |
| Spec → Build | Manual | Spec + `docs/design-system.md` + `docs/componentes.md` | `03-builds/[slug]/` |
| Testar build | Playwright | Build em `03-builds/` ou `src/` | Relatório de teste |
| Finalizar | Revisão contra spec | Build + spec | `04-output/[slug]-v[n].[ext]` |

---

## Regras Duras

1. **Specs são contratos.** Definem O QUÊ construir e critérios de aceitação. Não ditam a implementação linha-a-linha. O builder tem liberdade criativa.
2. **Nada vai para 04-output sem teste.** Landing pages precisam ser testadas em mobile (o avatar usa principalmente celular).
3. **Não construa sem spec.** Mesmo projetos pequenos têm spec leve. Previne retrabalho.
4. **Acessibilidade é obrigatória.** O avatar tem 55-75 anos. Fonte mínima 16px. Contraste adequado. Botões grandes. Sem pop-ups agressivos.
