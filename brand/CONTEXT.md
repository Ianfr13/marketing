# Brand — Douravita

Last updated: 2026-03-22

## O Que É Esse Workspace

Assets oficiais da identidade visual da Douravita. Fonte única de verdade para logos, cores, tipografia e elementos gráficos. Qualquer workspace que precisar de um asset visual puxa daqui.

---

## Estrutura de Pastas

```
brand/
├── CONTEXT.md          ← Você está aqui
├── logos/
│   ├── vs1/            ← Wordmark + asterisco (uso padrão: digital, anúncios, emails)
│   │   ├── png/        ← Fundo transparente, múltiplas cores do asterisco
│   │   ├── svg/        ← Vetorial, preferir para web e produção
│   │   └── com-fundo/  ← Versões com fundo branco
│   └── vs2/            ← Ícone de montanha + asterisco + wordmark (institucional)
│       ├── png/
│       ├── svg/
│       └── com-fundo/  ← Versões com fundo preto
├── elementos/          ← Asteriscos isolados em todas as cores (sem fundo, PNG)
├── fontes/
│   └── sora/
│       ├── Sora-VariableFont_wght.ttf   ← Arquivo único variável (recomendado para web)
│       └── static/     ← Arquivos por peso (Thin, Light, Regular, Medium, SemiBold, Bold, ExtraBold)
└── paleta/             ← PDF da paleta de cores oficial
```

---

## Qual Logo Usar

| Contexto | Versão | Formato |
|----------|--------|---------|
| Anúncio, email, post digital | VS1 (wordmark) | SVG ou PNG |
| Apresentação, institucional | VS2 (ícone + wordmark) | PNG |
| Fundo escuro | VS2/com-fundo ou VS1 versão branca | PNG |
| Landing page, código | VS1 | SVG (vetorial escala livre) |
| Elemento decorativo isolado | `elementos/` | PNG sem fundo |

---

## Cores por Arquivo

Os logos existem em múltiplas cores do asterisco. O padrão é:

| Cor do Asterisco | Hex | Arquivo (VS1 SVG) |
|-----------------|-----|-------------------|
| Dourado (padrão) | `#f1b82c` | `logos/vs1/svg/LOGO__Prancheta 1.svg` |
| Verde Médio | `#00a67d` | `logos/vs1/svg/LOGO_-02.svg` |
| Azul Claro | `#4390ce` | `logos/vs1/svg/LOGO_-04.svg` |
| Roxo | `#5a4b99` | `logos/vs1/svg/LOGO_-08.svg` |
| Preto | `#1d1d1b` | `logos/vs1/svg/LOGO_-06.svg` |

Consulte `../producao/docs/design-system.md` para a paleta completa e regras de uso.

---

## Tipografia

**Família:** Sora (8 pesos disponíveis)
**Arquivo variável:** `fontes/sora/Sora-VariableFont_wght.ttf` — um único arquivo cobre todos os pesos
**Google Fonts:** `https://fonts.google.com/specimen/Sora`

---

## O Que NÃO Fazer

- Não distorça proporções do logo
- Não use o logo sobre fundos com baixo contraste
- Não crie novas cores de asterisco fora da paleta oficial
- Não use fontes que não sejam Sora em peças da Douravita
