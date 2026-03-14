# Producao — Douravita

## O Que É Esse Workspace

A oficina de construção. Copys aprovadas da copy-room viram peças prontas aqui — landing pages, templates de e-mail HTML, páginas de venda, páginas de upsell. Pipeline de 4 etapas: brief → spec → build → entregável.

```
copy-room (copy aprovada) → producao (construção) → canais (distribuição)
```

---

## Onde Ir

| Você Quer... | Ir Para |
|-------------|---------|
| **Entender o pipeline** | `workflows/CONTEXT.md` |
| **Consultar padrões técnicos** | `docs/padroes-tecnicos.md` |
| **Ver componentes disponíveis** | `docs/componentes.md` |
| **Consultar design system** | `docs/design-system.md` |

**Não leia tudo.** Identifique a tarefa, carregue só o que precisa.

---

## Estrutura de Pastas

```
producao/
├── CONTEXT.md                  ← Você está aqui
│
├── docs/                       ← Docs de referência (carregar por tarefa)
│   ├── padroes-tecnicos.md     ← Qualidade de código, ferramentas, deploy
│   ├── componentes.md          ← Componentes reutilizáveis + pacotes
│   └── design-system.md        ← Identidade visual, layout, cores, tipografia
│
├── workflows/                  ← Pipeline de 4 etapas
│   ├── CONTEXT.md              ← Roteador do pipeline (LEIA ISSO para builds)
│   ├── 01-briefs/              ← O que construir (input da copy-room)
│   ├── 02-specs/               ← Plano técnico (contrato para o build)
│   ├── 03-builds/              ← Build ativo
│   └── 04-output/              ← Entregáveis finalizados
│
└── src/                        ← Código-fonte (landing pages, templates HTML)
```

---

## O Que Carregar

| Tarefa | Carregar Esses | Pular Esses |
|--------|---------------|------------|
| Brief → Spec | Brief de `01-briefs/`, `docs/padroes-tecnicos.md` | design-system, componentes |
| Spec → Build | Spec de `02-specs/`, `docs/design-system.md`, `docs/componentes.md`, `docs/padroes-tecnicos.md` | copy-room docs |
| Revisar build | A spec (como contrato) + o output do build | docs/ (a menos que checando padrão específico) |

---

## Skills & Ferramentas

| Skill / Ferramenta | Etapa | Propósito |
|-------------------|-------|----------|
| `/frontend-design` | 03-builds | Builds de landing pages, páginas de venda, templates HTML |
| `/webapp-testing` | 03-builds | Verificar que a landing page funciona — Playwright |
| `/pdf` | 04-output | Gerar PDFs (guias, relatórios, materiais de apoio) |
| Web Search MCP | 02-specs | Pesquisar referências, checar boas práticas de CRO, ferramentas atuais |

### Skills que Podem Ser Plugadas Aqui

- **CRO audit skill** — checar taxa de conversão, heatmap, pontos de atrito na LP
- **Acessibilidade skill** — WCAG para landing pages (importante para avatar 55+)
- **Performance skill** — Lighthouse, velocidade de carregamento para mobile
- **Deploy skill** — auto-deploy para staging quando build aprovado

---

## Regras Duras

1. **Specs são contratos.** Definem O QUÊ construir e critérios de aceitação. Não ditam a implementação linha-a-linha. O builder tem liberdade criativa.
2. **Nada vai para 04-output sem teste.** Landing pages precisam ser testadas em mobile (o avatar usa principalmente celular).
3. **Não construa sem spec.** Mesmo projetos pequenos têm spec leve. Previne retrabalho.
4. **Acessibilidade é obrigatória.** O avatar tem 55-75 anos. Fonte mínima 16px. Contraste adequado. Botões grandes. Sem pop-ups agressivos.
