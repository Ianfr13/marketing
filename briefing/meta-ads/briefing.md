# Briefing — Meta Ads Douravita

## A Marca

**Douravita** — ecossistema de longevidade para brasileiros 55+. Suplementação, conteúdo e acompanhamento para quem quer envelhecer com energia, força e autonomia.

- **Fundador:** Ian Francio
- **Site:** TBD (preencher URL oficial)
- **Destino padrão dos anúncios:** TBD (landing por produto — consulte [../../producao/workflows/04-output/](../../producao/workflows/04-output/))

## Produtos Anunciados

Portfólio de suplementos. Definir **um produto por campanha** (não anunciar vários no mesmo criativo). Para cada campanha, preencher:

- **Produto:** [nome — ex: Creatina Douravita]
- **Preço:** [R$ X,XX à vista / Y× de R$ Z]
- **Objetivo do anúncio:** [compra direta / lead / agendamento]
- **Destination URL:** [link da landing]

## O Que o Produto Entrega

Para cada campanha, listar (preencher):

- Entregável principal (o suplemento em si + dosagem)
- Benefício funcional primário (energia, força, memória, etc. — nunca promessa milagrosa)
- Benefício emocional (autonomia, menos dependência, voltar a X)
- Prova social / depoimento relevante
- Garantia / política de devolução
- Bônus (se houver — frete, ebook, consulta)

Conceito central: **longevidade ativa** — viver mais com autonomia, não apenas mais tempo.

## Audiências-Alvo

Referência completa: [../docs/avatar.md](../docs/avatar.md).

1. **Maria Aparecida — 62 anos** (primária, maior LTV)
   Viúva, aposentada, classe média urbana. Renda ~R$ 4.200/mês. SP/RJ/MG. Ativa no WhatsApp e Facebook. Dores: cansaço, solidão, medo de virar fardo. Linguagem: "não tenho mais pique", "estou derretendo".

2. **José Carlos — 59 anos** (secundária)
   Casado, aposentado técnico, classe C. Renda ~R$ 3.800/mês. Não admite problemas facilmente. Dores: rigidez matinal, perda de massa muscular, medo existencial de inutilidade.

3. **Filhos/filhas adultos (35-50 anos)** (terciária — compradores para os pais)
   Compram pra pai/mãe por preocupação. Ativos em Instagram e Facebook. Copy muda: foco em "presentear cuidado", "seus pais merecem".

## Estratégia de Targeting

- **Geografia:** Brasil — foco em SP, RJ, MG, RS, PR. Centros urbanos (classe C/B).
- **Interesses:** aberto (sem interest targeting) para audiência primária/secundária — deixar o pixel aprender. Para audiência terciária, pode usar interesses de "caregivers" / "pais idosos".
- **Idades:**
  - Primária (Maria/José): 55-70
  - Terciária (filhos): 35-55
- **Posicionamentos:** Facebook Feed + Stories + Reels · Instagram Feed + Stories + Reels. WhatsApp placement opcional (teste).
- **Horários com maior engajamento** (do avatar): 8h-10h, 14h-16h, 19h-21h.

## Credibilidade (Preencher por Produto)

A ser preenchido conforme cada produto/campanha:

- Credencial principal do fundador / formulador
- Número de clientes atendidos / tempo de mercado
- Selos / certificações (ANVISA, ISO, etc.)
- Depoimento real com nome + cidade (preferir Maria/pessoas reais do público)

**Regra:** nunca inventar prova social. Se não tem, não use.

## Pipeline Criativo

1. **Research** — Biblioteca de Anúncios do Meta. Buscar concorrentes de suplementos 55+ (Vitasay, Centrum, Pharmaton, marcas DR de Instagram). Mapear ângulos que estão rodando há 30+ dias (sinal de conversão).
2. **Ângulos** — combinar research + [../docs/voz.md](../docs/voz.md) + [../docs/objecoes.md](../docs/objecoes.md). Ângulos fortes para o avatar:
   - Transformação (antes/depois em linguagem real, sem hipérbole)
   - Prova social (depoimento de pessoa real com nome)
   - Autoridade (fundador/formulador fala — Ian ou especialista)
   - Pain-point (rigidez matinal, cansaço sem motivo, memória falhando)
   - Anti-promessa-milagrosa (confronta "bom demais pra ser verdade")
3. **Geração** — rascunho em [../rascunhos/](../rascunhos/). Skills disponíveis:
   - Copy text: fluxo 4 etapas do [../CONTEXT.md](../CONTEXT.md)
   - Criativo meme: `/meme-ad-generator`
   - Criativo cartoon: `/cartoon-ad-generator`
   - Criativo geral (static image): `/generate-ads`
4. **Revisão** — cheque contra voz.md (termos proibidos, promessas exageradas, tom infantilizado).
5. **Output** — lotes de 3 por ABO adset. 1080x1350 (feed), 1080x1920 (stories).

## Links-Chave

- Site Douravita: TBD
- Biblioteca de Anúncios (concorrentes): `https://www.facebook.com/ads/library/`
- Landing pages em produção: [../../producao/workflows/04-output/](../../producao/workflows/04-output/)
- Copy final aprovada: [../final/](../final/)
- Convenção de nomes: [naming-convention.md](naming-convention.md)
