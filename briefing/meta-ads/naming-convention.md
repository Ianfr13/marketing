# Convenção de Nomes — Meta Ads Douravita

## Formato

Cada nível usa `–` (en dash) como delimitador. Todo nome começa com a tag da marca.

### Campaign

```
[Marca] – Produto – Tipo de Budget – Fase – Objetivo
```

**Exemplo:** `[DVT] – Creatina – ABO – Teste – Compra`

### Ad Set

```
[Marca] – Produto – Tipo de Targeting (Detalhe) – Região – Ângulo – $Budget/dia
```

**Exemplo:** `[DVT] – Creatina – Aberto (Broad) – BR/Sudeste – Transformacao – R$50/dia`

### Ad

Curto e descritivo — o que o anúncio é.

```
Nome do Criativo – Variante de Copy
```

**Exemplos:**
- `Depoimento-Maria – Med`
- `Antes-Depois-v2 – Long`
- `Rigidez-Manha – Short`
- `Meme-Drake-Creatina – Med`

---

## Valores dos Campos

### Tag da Marca

| Tag | Marca |
|-----|-------|
| [DVT] | Douravita |

### Produto

Nome curto do produto (ex: `Creatina`, `Colageno`, `Multivit`). Um produto por campanha.

### Tipo de Budget (Campaign)

- `ABO` — Ad Set Budget Optimization
- `CBO` — Campaign Budget Optimization
- `Adv+` — Advantage+ Shopping/Campaign

### Fase (Campaign)

- `Teste` — criativos/ângulos novos, fase de aprendizado
- `Escala` — vencedores comprovados, aumentando budget
- `Retargeting` — audiências quentes

### Objetivo (Campaign)

- `Compra` — otimizando para compra
- `LPV` — Landing page views
- `Trafego` — cliques no link
- `Lead` — geração de lead (cadastro/WhatsApp)
- `Msg` — mensagens (WhatsApp/DM)

### Tipo de Targeting (Ad Set)

- `Aberto (Broad)` — sem interesses, deixar pixel aprender
- `Aberto (Advantage+)` — audiência Advantage+
- `Interesse (Saude 55+)` — interesse em saúde/suplementos
- `Interesse (Caregivers)` — filhos cuidando de pais (audiência terciária)
- `LAL (Compra 1%)` — lookalike 1% de compradores
- `LAL (LPV 1%)` — lookalike 1% de quem viu landing
- `RT (Web 30d)` — retargeting visitantes do site 30d
- `RT (IG 90d)` — retargeting quem engajou no IG 90d
- `RT (VV 75%)` — retargeting 75% de vídeo visto

### Região (Ad Set)

- `BR` — Brasil todo
- `BR/Sudeste` — SP/RJ/MG/ES
- `BR/Capitais` — capitais dos estados foco (SP, RJ, BH, POA, CTB)
- `BR/Sul+Sudeste` — SP/RJ/MG/ES/PR/SC/RS
- `SP` — só São Paulo (estado)
- `SP-Capital` — cidade de São Paulo

### Ângulo (Ad Set)

- `Transformacao` — antes/depois, evolução, recuperar
- `Prova-Social` — depoimentos reais, reviews
- `Autoridade` — fundador, especialista, formulação
- `Pain-Point` — problema (rigidez, cansaço, memória)
- `Anti-Milagre` — confronta promessas falsas do mercado
- `Filho-Cuida-Pai` — presenteando cuidado (audiência terciária)
- `Humor` — meme / leveza
- `Value-Stack` — o que você recebe (itens + garantia + bônus)

### Nome do Criativo (Ad)

Nome descritivo curto do criativo (ex: `Depoimento-Maria`, `Rigidez-Manha`, `Meme-Drake`, `Jose-Depoimento-v2`).

### Variante de Copy (Ad)

- `Short` — abaixo de 125 caracteres
- `Med` — 2-3 frases
- `Long` — 3-4 frases com quebras de linha

---

## Exemplo de Campanha Completa

| Nível | Nome |
|-------|------|
| Campaign | `[DVT] – Creatina – ABO – Teste – Compra` |
| Ad Set 1 | `[DVT] – Creatina – Aberto (Broad) – BR/Sudeste – Transformacao – R$50/dia` |
| Ad Set 2 | `[DVT] – Creatina – Aberto (Broad) – BR/Sudeste – Prova-Social – R$50/dia` |
| Ad Set 3 | `[DVT] – Creatina – Aberto (Broad) – BR/Sudeste – Pain-Point – R$50/dia` |
| Ad Set 4 | `[DVT] – Creatina – Interesse (Caregivers) – BR/Sudeste – Filho-Cuida-Pai – R$50/dia` |
| Ad (ex) | `Depoimento-Maria – Med` |

## Notas

- Nunca usar caracteres especiais que quebrem parsing (`/`, `\`, `|`, `:`) dentro dos campos — troque por palavra.
- Budget sempre em R$ (reais) — mercado Douravita é BR.
- Manter `–` (en dash, U+2013) como separador, não `-` (hífen), pra facilitar parsing depois.
