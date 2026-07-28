---
name: advertorial-copy
description: 'Escrever advertoriais — artigos de venda longos em formato editorial (não é VSL, não é página de vendas, não é email) — usando o método do Felipe destilado. Use SEMPRE quando o usuário pedir "advertorial", "artigo de venda longo", "pré-venda em formato editorial", "lead longo editorial", "advertorial Felipe", "advertorial para suplemento", ou mencionar formatos do método ("história 1ª pessoa", "entrevista médica", "depoimento chocante"). Use também quando o usuário descrever produto + ângulo + oferta com claro intuito de página editorial longa (20+ páginas). NÃO use para VSL (use vsl-copywriting), e-mail (use email-sequence), post de IG/FB (use canais), blog SEO (use seo-blog-architect), ou criativo estático (use generate-ad). Em caso de dúvida entre advertorial e VSL: advertorial é texto/imagem em página web; VSL é vídeo com transcrição.'
---

# Advertorial Copy (método Felipe)

Pipeline pra escrever advertoriais de alta conversão pra tráfego frio — artigos longos em formato editorial que abrem em problema dramático, constroem mecanismo único, apresentam o produto e fecham no checkout. Método destilado da aula do Felipe: 400 vendas/dia × R$ 297 (fígado), R$ 70-80k/dia (visão).

---

## Princípios não-negociáveis (ler antes de qualquer coisa)

Estes três princípios diferenciam advertorial de página de venda comum. Sem eles, qualquer estrutura linda vira lugar-comum.

### 1. Esconder o tempo todo

Drama é primário, solução é secundária. Quanto mais lê, mais compra. **Não revelar nome do produto antes do bloco de mecanismo (~50% da peça)**. Não dar a oferta antes da etapa 3. Cliente que adivinha "isso aqui é propaganda" desce. Cliente que pensa "preciso saber como termina" lê 40 páginas.

### 2. Equação do desejo: Contraste → Desejo → Dopamina → Ação

Lead **cria estresse** (cortisol). Corpo **mantém estresse** (piora, tentativas falhadas, elasticidade do problema). Solução **libera dopamina** (antecipação do alívio). Dopamina **gera ação** (CTA).

Se você libera o estresse cedo (apresenta solução logo), perdeu o cliente — ele não tem mais motivo pra continuar lendo.

### 3. Anúncio = primeiro bloco do advertorial

O criativo que traz o tráfego **inicia a narrativa** que continua no advertorial até o checkout. Mesma emoção, mesmo personagem (ou consistente), mesmo mecanismo. **Não pode ter dissonância.** Cliente clica em "9 em cada 10 cadáveres têm parasitas no fígado" e abre advertorial sobre colesterol → desce em 3 segundos. Sincronizar (Step 7) é parte do trabalho, não opcional.

---

## Tom e reconciliação com regra Douravita

A regra geral do projeto Douravita é **future pacing positivo** — criativos falam do BOM que VAI TER, nunca do RUIM que vai PERDER. Advertorial é **exceção parcial**, não substituição:

| Bloco do advertorial | Tom | Por quê |
|----------------------|-----|---------|
| Lead (Perfurar) → tudo piorou → diante do problema | **Felipe puro** — dor/medo/pesadelo | É o motor de scroll. Sem cortisol não há dopamina. |
| Descoberta + mecanismo + mecanismo da solução | Transição (curiosidade, esperança contida) | Vai liberando a tensão. |
| Primeiras impressões + vislumbre + finalmente deu certo | **Future pacing positivo** (Douravita) | O cliente é levado a se ver no estado desejado. |
| Oferta + CTAs + FAQ + garantia | Future pacing positivo | "Voltar a subir escada", "lembrar nomes dos netos", não "morrer cedo". |

**Aplicação prática:** no Step 5 (Escrita), o autor mantém o tom dramático até o personagem encontrar a solução. A partir daí, tom Douravita. Etapa 3 (Torcer a lâmina) e a oferta inteira ficam em chave **vida boa que VAI ter**, não "ruim que vai evitar".

---

## Workflow

## Regra dura: pesquisa primeiro

**Não escrever advertorial sem research.**

```
offer-research (clássicos + SwipeFlow se houver)
  → brief salvo
  → usuário confirma
  → SÓ ENTÃO Steps 2–7 (compliance, formato, escrita…)
```

Se o usuário pedir advertorial sem brief: **parar**, rodar **`offer-research`**, confirmar brief, depois continuar.  
**Proibido** pular pesquisa ou inventar mecanismo/dor/prova.

### Step 0 — Pesquisa (não é opcional)

**Sem pesquisa, brief é circular.** Felipe começa AQUI, sempre.

**Caminho obrigatório (plugin offer-copy):** skill **`offer-research`**  
→ clássicos (`classic-sales-letters`) + SwipeFlow se MCP ok → brief de oferta.

Se o brief **já existir e estiver completo** (Camada 1+2), pular para Step 2 (compliance) / Step 3 (formato).

Só se `offer-research` for impossível (sem rede/scrape e sem brief):  
ler [references/pesquisa-e-linguagem.md](references/pesquisa-e-linguagem.md) e montar mínimo:

- **Swift file:** 3-4 advertoriais/VSLs concorrentes em blocos  
- **Voz do prospect:** 10-15 frases reais  
- **Mecanismo** com apoio científico  

Mesmo nesse fallback, **não escrever o advertorial** até o brief estar preenchido e validado.

### Step 1 — Brief estruturado (em parceria)

Preferir o brief de **`offer-research`** (`oferta-*-brief.md`). Schema: [references/brief-schema.md](references/brief-schema.md).

- **Camada 1** — input do usuário (produto, oferta, CTA): exigir.  
- **Camada 2** — output da pesquisa: só depois do Step 0 / offer-research.

Camada 1 incompleta → parar e pedir.  
Camada 2 incompleta → **voltar ao Step 0 / offer-research**, não adivinhar.

Template oferta (plugin): `offer-research` → `assets/offer-brief-template.md`.

### Step 2 — Compliance check

Ler [references/compliance-e-risco.md](references/compliance-e-risco.md). Antes de escrever, validar:

- Claims do produto cabem em **suplemento alimentar Anvisa** (não medicamento).
- Cenas e claims passam na **Meta health policy** (sem cura, sem before/after corporal direto, sem ED em imagem clara).
- Personagens médicos são **reais com autorização** (CFM 1.974/11), não fabricados.
- Comparativos não citam marcas concorrentes por nome (Lei 9.279/96).
- Uso de imagem/nome de famoso só na variante legal ("mesmo composto", não endosso).

Sinalizar qualquer risco antes de produzir copy. É mais barato consertar brief do que reescrever advertorial.

### Step 3 — Escolher formato

| Formato | Quando usar | Reference |
|---------|-------------|-----------|
| **História 1ª pessoa** | Padrão recomendado. Tráfego frio, público 40+, qualquer nicho. | [formato-historia.md](references/formato-historia.md) |
| **Entrevista médico/repórter** | Produtos com mecanismo "novo demais" que precisam de autoridade científica. Caso parasitas/fígado. | [formato-entrevista.md](references/formato-entrevista.md) |
| **Chocante (depoimento)** | Resultado tangível espetacular + nicho cético. Caso papa-gordura. | [formato-chocante.md](references/formato-chocante.md) |
| **Super Estrutura (famoso)** | Famoso com problema público real, afinidade-etária. Apenas variante legal. | [formato-super-estrutura.md](references/formato-super-estrutura.md) |

Se o usuário não especificou, sugerir História 1ª pessoa. Pedir confirmação antes de escrever.

### Step 4 — Escrever o advertorial principal

Seguir a anatomia do formato escolhido. Universais (válidos pra todos):

- **1ª pessoa sempre** (mesmo nos formatos não-narrativos, o paciente fala em 1ª pessoa).
- **Snapshots**, não descrições. Cenas curtas estilo quadrinho. Reações físicas, não adjetivos abstratos.
- **Drama na ação** — começar na cena, não na introdução do narrador.
- **Esconder o tempo todo** (Princípio 1) — não revelar produto, ingrediente ou marca antes do bloco de mecanismo da solução.
- **Bloco "diante do problema não é negociável"** — momento de virada psicológica obrigatório.
- **Elasticidade do problema** — efeito dominó (problema A → problema pior B → catástrofe C). Aumenta urgência.
- **Transição de tom** após "finalmente deu certo": daqui pra frente, **future pacing positivo**.
- **5 CTAs ao longo da peça**, não 1.
- **Após o 1º CTA, continuar com FAQ + provas + mais CTAs** — os 6-7% que descem mais ainda convertem.
- **Sem regra de tamanho.** 40 páginas com ROI 3.5 é normal.

### Step 5 — Gerar 3-5 variações de lead

Lead = primeira página até o primeiro CTA implícito. É a parte de maior alavancagem (Felipe: VSL de visão de R$ 7-8k/dia pra R$ 70-80k/dia só mexendo no lead).

Ler [references/variacoes-de-lead.md](references/variacoes-de-lead.md). Produzir leads alternativos **variando UM eixo por vez** (emoção, hook, ângulo, formato). Anotar no topo de cada lead o que ele testa, pra iteração futura ter sinal.

### Step 6 — Sincronizar com o anúncio

Antes de entregar, conferir: o **criativo** (peça de tráfego que vai apontar pro advertorial) tem **mesma emoção, mesmo personagem (ou tom consistente), mesmo gancho de mecanismo**? Se sim, OK. Se não, **avisar o usuário** que o anúncio precisa ser ajustado ou o lead precisa ser reescrito pra casar com o anúncio. Dissonância mata conversão.

Se o usuário ainda não tem anúncio, **propor um esboço de hook de anúncio** alinhado com o lead do advertorial (1-2 variações).

### Step 6b — Human Pass AUTOMÁTICO (obrigatório)

Depois do advertorial principal + leads + hooks, **sem pedir permissão**, rodar:

| # | Skill | Escopo |
|---|--------|--------|
| 1 | **`dumbify`** | Blocos de mecanismo / ciência / FAQ (leitura 55+) |
| 2 | **`anti-ai-writing`** | **Full** no texto editorial (prosa) |
| 3 | **`humanizer`** | Passada final AI-isms (Wikipedia patterns) |
| 4 | **voz.md** | Sem idoso / milagre / cura / terceira idade |

Em **cada lead A/B/C** e no **hook de anúncio**: anti-ai + humanizer.

Referência: [../../references/human-pass.md](../../references/human-pass.md)  
**Proibido salvar/entregar** sem:

```
HUMAN PASS: dumbify ✅ | anti-ai ✅ | humanizer ✅ | voz.md ✅
```

### Step 7 — Salvar

Saída em markdown no **workspace da oferta ativa** — a mesma pasta de onde veio
o brief, para o rascunho não se desgrudar da oferta (e não misturar quando
várias convivem):

```
.offer/<oferta>/rascunhos/advertorial-[produto]-[angulo]-rascunho.md
```

Aprovado, vai para `.offer/<oferta>/aprovadas/[produto]-advertorial-final.md`.

Estrutura do arquivo:

```markdown
# Advertorial — [Produto] / [Ângulo] / [Formato]

> Brief usado: [resumo de 1 linha]
> Formato: [História 1ª pessoa / Entrevista / Chocante / Super Estrutura]
> Compliance: [checked — ver compliance-e-risco.md]

---

## Advertorial principal

[Texto completo, 20-40 páginas, com CTAs numerados, transição de tom marcada]

---

## Variações de lead

### Lead A — Emoção: X | Hook: Y | Ângulo: Z | Formato: W
[Texto até primeiro CTA]

### Lead B — ...
[...]

---

## Esboço de hook de anúncio (Step 6)

[1-2 hooks de anúncio sincronizados com o lead vencedor da hipótese principal]

---

## Notas de teste

- Hipótese principal: [qual emoção/ângulo vence]
- Eixo de comparação: [o que cada lead testa]
- Próxima iteração: [se vencedor for X, próxima variação testa Y]
- Riscos compliance sinalizados: [se houver]
```

---

## Princípio inegociável de iteração

Teste. Edite a copy **10-20 vezes** antes de matar. Não fica preso a um formato — mudança de formato cria novidade (mesma copy vira "produto novo"). **Empresário > copywriter**: olhar os dados do negócio inteiro, não só a peça. Mecanismo errado mata mais que copy mediano com mecanismo certo.
