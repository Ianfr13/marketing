# Sequência de Recuperação de Checkout — Douravita

**Tipo:** Sequência de emails (4 emails)
**Objetivo:** Recuperar vendas de pessoas que chegaram ao checkout e não finalizaram
**Produto:** Creatina Douravita (adaptar se for outro produto)
**Status:** rascunho
**Trigger:** Abandono de checkout (pessoa preencheu dados mas não pagou)

---

## Cadência

| Email | Disparo | Assunto | Objeção que quebra |
|-------|---------|---------|-------------------|
| 1 | 1h após abandono | Lembrete empático | Distração / esquecimento |
| 2 | 24h após | Segurança + garantia | Medo de comprar online + preço |
| 3 | 48h após | Prova social | "Não funciona" + "é tarde demais" |
| 4 | 72h após | Última chance | Urgência + custo da inação |

---

## Email 1 — Lembrete Empático (1h após abandono)

**Assunto:** Você deixou algo para trás
**Preview:** Seu pedido ainda está esperando por você.

---

Oi, {{nome}}.

Você estava quase lá — mas algo interrompeu.

Pode ter sido o telefone tocando, o neto chamando, ou simplesmente uma dúvida que apareceu na hora. Acontece. Sem problema nenhum.

Seu pedido ainda está salvo, exatamente como você deixou. Nada expirou, nada mudou.

Se quiser retomar de onde parou, é só clicar aqui:

**[Finalizar meu pedido →]({{link_checkout}})**

Se tiver qualquer dúvida, responda este email ou chame no WhatsApp: {{whatsapp}}. Tem gente de verdade do outro lado.

Um abraço,
Equipe Douravita

---

## Email 2 — Segurança + Garantia (24h após abandono)

**Assunto:** Uma coisa que você precisa saber antes de decidir
**Preview:** Sua compra tem risco zero. Literalmente.

---

Oi, {{nome}}.

Ontem você chegou perto de dar um passo importante pela sua saúde. E se o que te travou foi uma dúvida — é justo. Você tem todo direito de ser cauteloso(a).

Então vou ser direto com você:

**Sua compra tem garantia de 30 dias.** Se não gostar, se não sentir diferença, se simplesmente mudar de ideia — devolvemos seu dinheiro. Sem perguntas, sem burocracia.

Sobre a segurança da compra:
- Pagamento protegido com a mesma tecnologia dos bancos
- Boleto, Pix ou cartão — você escolhe
- Suporte humano pelo WhatsApp se precisar de ajuda em qualquer etapa
- Produto registrado na ANVISA, fabricado em laboratório certificado GMP

Quem compra com a gente não arrisca nada. O único risco é continuar adiando.

**[Quero finalizar meu pedido →]({{link_checkout}})**

Se preferir falar com alguém antes, estamos aqui: {{whatsapp}}

Um abraço,
Equipe Douravita

---

## Email 3 — Prova Social (48h após abandono)

**Assunto:** "Quase não comprei. Ainda bem que voltei."
**Preview:** O que pessoas como você estão dizendo.

---

Oi, {{nome}}.

Sabe o que a gente mais ouve de quem quase desistiu?

> "Eu fiquei com o pé atrás. Já tinha tentado outros suplementos e nenhum funcionou. Mas em 3 semanas com a creatina Douravita, meu marido perguntou o que estava diferente em mim. Estou mais disposta, acordo com mais energia, e até minha memória melhorou."
> — **Maria Helena, 64 anos, Belo Horizonte**

> "Achei que era coisa de academia, de gente nova. Mas meu geriatra disse que creatina é o suplemento mais estudado para quem tem mais de 55 anos. Comecei faz 2 meses. Subo as escadas do prédio sem parar no meio."
> — **Antônio Carlos, 67 anos, Curitiba**

Essas pessoas estavam exatamente onde você está agora. Com dúvida. Com medo de gastar em algo que talvez não funcionasse.

A diferença? Elas decidiram testar — sabendo que tinham 30 dias de garantia.

São mais de 500 estudos publicados mostrando os efeitos da creatina em adultos acima de 55: mais força muscular, mais energia, mais clareza mental. Não é promessa — é ciência.

**[Quero experimentar com garantia →]({{link_checkout}})**

Um abraço,
Equipe Douravita

---

## Email 4 — Última Chance (72h após abandono)

**Assunto:** Última mensagem sobre seu pedido
**Preview:** Depois desta, não vamos mais insistir.

---

Oi, {{nome}}.

Esta é a última vez que vamos falar sobre seu pedido.

Não porque queremos pressionar — mas porque respeitamos seu tempo e sua decisão. Se não for o momento certo, tudo bem. De verdade.

Mas antes de encerrar, quero te deixar com uma pergunta:

**Quanto você já gastou no último ano tratando sintomas — consultas, exames, remédios para dor, para sono, para cansaço?**

A creatina Douravita custa menos de R$ 3 por dia. Uma medida no café da manhã. Sem treinos especiais, sem dietas, sem complicação. E se em 30 dias você não sentir diferença, devolvemos cada centavo.

O custo de tentar é baixo. O custo de continuar adiando... esse você já conhece.

**[Finalizar meu pedido →]({{link_checkout}})**

Independente da sua decisão, desejamos saúde e energia para você.

Com respeito,
Equipe Douravita

---

## Notas de Implementação

- **Personalização obrigatória:** {{nome}}, {{link_checkout}}, {{whatsapp}}
- **Parar a sequência** se a pessoa comprar em qualquer etapa
- **Horários de envio recomendados:** 8h–10h ou 19h–21h (horários de maior engajamento do avatar)
- **Remetente:** nome pessoal da equipe (ex: "Ana da Douravita"), não "noreply"
- **Reply-to:** email que alguém lê de verdade
- **Integração:** Resend MCP (`npx resend-mcp`) para disparo
