# Design System — Douravita

## Identidade Visual

Assets oficiais em `brand/` na raiz do repo. Consulte `brand/CONTEXT.md` para navegação.

---

## Logo

**Duas versões:**
- **VS1** — wordmark "DouraVita" + asterisco (uso padrão: digital, anúncios, emails)
- **VS2** — ícone de montanha + asterisco + wordmark (uso: institucional, apresentações)

O asterisco é o elemento-chave da identidade — aparece em múltiplas cores conforme o contexto.

**Arquivos:**
- SVG: `brand/logos/vs1/svg/ e brand/logos/vs2/svg/`
- PNG: `brand/logos/vs1/png/ e brand/logos/vs2/png/`
- Elementos isolados (sem fundo): `brand/elementos/`

---

## Cores

### Paleta Principal

| Nome | Hex | Uso |
|------|-----|-----|
| Dourado | `#f1b82c` | CTA principal, asterisco padrão, destaques de conversão |
| Preto Suave | `#1d1d1b` | Texto do logo, headlines, corpo de texto |
| Branco | `#FFFFFF` | Fundos primários |
| Cinza Fundo | `#f2f2f2` | Fundos secundários, seções alternadas |

### Paleta Estendida (Cores do Sistema)

O asterisco e elementos gráficos podem usar qualquer cor abaixo por contexto (produto, campanha, canal):

| Nome | Hex | Uso |
|------|-----|-----|
| Azul Claro | `#4390ce` | Confiança, saúde cognitiva, conteúdo educativo |
| Azul Escuro | `#004f80` | Credibilidade institucional, fundo escuro |
| Verde Médio | `#00a67d` | Vitalidade, energia, benefícios físicos |
| Verde Escuro | `#005b3e` | Saúde natural, longevidade |
| Roxo Médio | `#5a4b99` | Bem-estar mental, equilíbrio |
| Roxo Escuro | `#40277e` | Premium, versões de fundo escuro |

**Regra de acessibilidade:** Contraste mínimo 4.5:1 entre texto e fundo (WCAG AA). Obrigatório para avatar 55+.

---

## Tipografia

**Família:** Sora — disponível em `brand/fontes/sora/`
**Web:** `https://fonts.google.com/specimen/Sora`

Pesos disponíveis: Thin (100), ExtraLight (200), Light (300), Regular (400), Medium (500), SemiBold (600), Bold (700), ExtraBold (800)

| Elemento | Fonte | Tamanho | Peso |
|---------|-------|---------|------|
| Headline H1 | Sora | 36-48px desktop / 28-36px mobile | Bold (700) |
| Headline H2 | Sora | 28-36px desktop / 22-28px mobile | SemiBold (600) |
| Headline H3 | Sora | 20-24px | SemiBold (600) |
| Corpo | Sora | **Mínimo 16px** / 18px preferido | Regular (400) |
| Lead/Subtítulo | Sora | 18-20px | Regular (400) |
| Label/CTA | Sora | 16-18px | Bold (700) |

**Regra crítica para o avatar:** Nunca abaixo de 16px para qualquer texto de conteúdo. O avatar tem dificuldade com fontes pequenas.

---

## Botões e CTAs

| Tipo | Estilo | Uso |
|------|--------|-----|
| CTA Principal | Fundo dourado, texto branco, bordas arredondadas | Ação principal de conversão |
| CTA Secundário | Borda dourada, texto dourado, fundo transparente | Ação secundária |
| CTA de Urgência | Vermelho ou laranja, texto branco | Countdown, última chance |

**Regra de acessibilidade:** Área de toque mínima 44x44px. Botões com espaçamento lateral de pelo menos 8px entre si.

---

## Layout de Landing Page

### Estrutura Padrão (Hero → Oferta)

1. **Hero Section** — Headline principal + subheadline + imagem/vídeo + CTA acima da dobra
2. **Prova social** — Depoimentos ou número de clientes/avaliações
3. **Problema** — Identifica as dores do avatar (com empatia, não drama excessivo)
4. **Solução / Mecanismo** — Como o produto funciona biologicamente
5. **Benefícios** — Lista com ícones. Benefícios, não features.
6. **Prova científica** — Estudos, certificações, parceiros médicos
7. **Depoimentos detalhados** — Com foto, nome, idade. Real.
8. **Oferta** — Produto, preço, o que está incluso
9. **Garantia** — Destaque visual. Remove o risco.
10. **FAQ** — Responde objeções em formato de perguntas
11. **CTA final** — Repetir a oferta + urgência se aplicável

### Regras de Layout

- **Mobile first.** Design começa em 375px.
- **Seções alternadas:** Fundo branco → cinza claro → branco. Facilita leitura e escaneamento.
- **Imagens do avatar:** Mostrar pessoas de 55-70 anos, ativas, sorridentes, não estereotipadas.
- **Espaçamento generoso:** Padding e margem maiores que o padrão — o avatar prefere conteúdo "arejado".
- **Sem pop-ups intrusivos:** Podem frustrar e afastar o avatar 55+. Se usar exit-intent, que seja simples.

---

## Imagens e Visuais

- **Pessoas:** Mostrar adultos de 55-70 anos, ativos, saudáveis, sorridentes. Não "idosos frágeis".
- **Atividades:** Caminhadas, jardinagem, tempo com netos, viagens — não academia de musculação.
- **Produto:** Fotos reais do produto, embalagem, código ANVISA visível.
- **Ícones:** Limpos, simples, reconhecíveis. Sem ícones hipster ou minimalistas demais.
- **Infográficos:** Dados científicos em visual simples. Nunca sobrecarregado.
