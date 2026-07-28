# Variações de Lead

Lead = primeira página até o primeiro CTA implícito (descida pra próxima seção). É a parte de maior alavancagem do advertorial.

**Felipe:** VSL de visão saiu de R$ 7-8k/dia pra **R$ 70-80k/dia** só mexendo no lead. Mesma oferta, mesmo corpo, mesmo CTA — só o lead mudou.

## Princípio: variar UM eixo por vez

Não variar tudo de uma vez. Se você muda emoção + hook + ângulo de mecanismo + comprimento ao mesmo tempo, e o teste der diferença, você não sabe qual mudança moveu a métrica.

**Sempre:**
- Manter constantes: corpo do advertorial, oferta, CTA, garantia.
- Variar: **um eixo do lead por versão**.

## Os 4 eixos de variação

### Eixo 1 — Emoção primária

Mesma cena, mesmo personagem, mas reescrever pra emoção diferente.

| Emoção | Postura do leitor | Origem |
|--------|-------------------|--------|
| **Dor** | Sensorial, isolado. Foco na sensação física. | Felipe |
| **Medo** | Antecipação de catástrofe. Foco no que vem. | Felipe |
| **Vergonha** | Exposição pública. Foco em quem viu. | Felipe |
| **Desespero** | Tudo que tentou falhou. Foco no acúmulo. | Felipe |
| **Desgosto** | Repulsa sensorial. Foco no que cheira / parece / soa. | Felipe |
| **Indignação** | "Eles te enganaram". Foco em vilão (indústria, médico, governo). | **Extensão Douravita** — não está na aula do Felipe. Testar com cautela; em saúde 55+ pode disparar bandeira Meta ("atributos pessoais negativos"). |

**Quando testar emoção:** quando você não tem certeza de qual emoção dominante do nicho. Felipe: ED responde a vergonha + desgosto. Articulação responde a dor + desespero. Renda extra responde a indignação + esperança.

### Eixo 2 — Hook (formato da primeira frase)

Mesma emoção, mesmo personagem, mas o **gatilho de abertura** muda.

| Hook | Padrão |
|------|--------|
| **Confissão chocante** | "Tive que parar de tomar isso..." |
| **Pergunta direta** | "Você acorda de manhã com gosto amargo na boca?" |
| **Cena dramática** | "Tirei os pés da cama. Bam!..." |
| **Estatística + indignação** | "9 em cada 10 brasileiros acima de 50..." |
| **Autoridade desafiando o status quo** | "Tudo que sua médica te disse sobre [problema] está errado." |
| **Quebra de tabu** | "Vou te contar uma coisa que nenhuma cliente confessaria pra amiga..." |
| **Negação inicial** | "Eu jurava que ia funcionar comigo, igual funcionou pra todo mundo. Mas..." |

**Quando testar hook:** quando a emoção está validada mas a taxa de scroll passada do 1º parágrafo está baixa.

### Eixo 3 — Ângulo do mecanismo do problema

A "nova causa" pode ser apresentada de diferentes ângulos. Mantém o personagem e a emoção, muda o **vilão** que será revelado.

Felipe (colesterol):
- Ângulo A: "80% do colesterol vem do fígado, não da comida."
- Ângulo B: "Estatinas pioram porque destroem a CoQ10."
- Ângulo C: "Existe um pico noturno de colesterol que ninguém te conta."

Felipe (próstata):
- Ângulo A: "Não é DHT. São fungos por urina retida."
- Ângulo B: "É inflamação crônica do trato urinário."
- Ângulo C: "É deficiência de zinco nas glândulas."

**Quando testar ângulo:** quando o nicho está saturado com 1-2 mecanismos e você suspeita que um terceiro pode ressoar.

### Eixo 4 — Formato do lead

| Formato | Característica | Origem |
|---------|----------------|--------|
| **Snapshot longo** | 1 cena de 200-300 palavras, imersiva. | Felipe (História 1ª pessoa) |
| **Vinheta rápida** | 3-4 cenas curtas de 30-50 palavras cada, ritmo acelerado. | Felipe (snapshots por emoção) |
| **Manchete de notícia** | Lead em formato de reportagem, com data, cidade, citação. | Felipe (Entrevista / Chocante) |
| **Carta pessoal** | "Querida [Nome leitora]," — direto ao leitor, intimista. | **Extensão Douravita** — não está na aula. Boa pra nichos íntimos (ED, vergonha). |
| **Email vazado** | "O email que [autoridade] não queria que você lesse." | **Extensão Douravita** — não está na aula. Cuidado com claim de autoridade não-autorizada (CFM). |

**Quando testar formato:** quando emoção/hook/ângulo estão validados mas a leitura está sentindo "lenta demais" ou "apressada demais" pelo público.

## Como gerar 3-5 variações na prática

Quando o usuário pedir advertorial, **sempre entregar 3-5 leads alternativos**. Plano padrão:

### Plano de 3 leads (mínimo)

1. **Lead A — emoção dominante esperada** (a sua hipótese principal, baseada no brief). Hook padrão da emoção (confissão chocante ou cena dramática).
2. **Lead B — mesma emoção, hook diferente.** Testa o gatilho de abertura.
3. **Lead C — emoção secundária + hook diferente.** Testa a hipótese da emoção.

### Plano de 5 leads (preferível)

1. Lead A — emoção dominante esperada + hook padrão.
2. Lead B — mesma emoção + hook alternativo.
3. Lead C — emoção secundária + hook padrão.
4. Lead D — mesma emoção do A + ângulo diferente do mecanismo.
5. Lead E — formato alternativo (vinheta rápida vs snapshot longo).

**Documentar o que cada lead testa.** Em cada arquivo, no topo:

```markdown
### Lead C — Emoção: desespero | Hook: vinheta rápida | Ângulo: causa noturna

[texto do lead]
```

Sem essa anotação, depois do teste o usuário não sabe o que ganhou nem como iterar.

## Critério de "lead pronto pra teste"

Antes de entregar o pacote de leads:

- [ ] Cada lead começa **na ação**, não na introdução do narrador.
- [ ] Cada lead tem **pelo menos uma reação física** (não só abstrato).
- [ ] Cada lead **esconde a solução** — não revela produto, ingrediente ou nome da marca.
- [ ] Cada lead termina com **gancho** pro próximo bloco ("o que eu ia descobrir nos próximos 7 dias mudaria...").
- [ ] Os leads variam **um eixo identificável** entre si, não 3-4 ao mesmo tempo.
- [ ] Anotado no topo: emoção, hook, ângulo, formato.

## Iteração — não abandonar a copy

Felipe: top 1 do ClickBank edita a copy **10-20 vezes**. Antes de matar um advertorial:

1. Identificar bloco onde retenção cai (mapa de calor — Microsoft Clarity).
2. **Manter versão atual rodando.**
3. Duplicar página → reconstruir só o bloco fraco.
4. Testar A/B.
5. Repetir.

**Onde os blocos costumam falhar:**

- Headline fraca → refazer lead inteiro.
- Sai no corpo → revisar clareza, analogias, provas, simplicidade.
- Chegou no checkout mas não converte → ajustar segurança, preço, garantia ou fatia de público (não é problema da copy).

**Antes de subir uma copy nova:** fazer 2-3 rascunhos em **dias diferentes**. Cabeça oxigenada pega coisas que cabeça grudada não pega.
