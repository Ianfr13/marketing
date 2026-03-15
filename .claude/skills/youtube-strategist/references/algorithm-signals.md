# YouTube Algorithm — Deep Dive (2025-2026)

## Os 5 Sistemas de Recomendacao

YouTube nao tem UM algoritmo — tem cinco sistemas independentes, cada um otimizado para um tipo diferente de intencao do viewer.

### 1. Home Feed
**O que mostra**: Videos que o viewer provavelmente vai gostar, mesmo sem buscar.
**Sinais principais**:
- Historico de visualizacao (temas, canais, formato)
- Performance do video (CTR + retencao dos primeiros viewers)
- Satisfacao medida (surveys + sinais comportamentais)
- Freshness (videos recentes tem boost inicial)

**Implicacao**: Para aparecer no Home, o video precisa de CTR alta (thumb+titulo atrativo) E retencao alta (conteudo entrega o prometido). Um sem o outro nao funciona.

### 2. Suggested Videos (Sidebar/Next)
**O que mostra**: Videos relacionados ao que o viewer acabou de assistir.
**Sinais principais**:
- Videos frequentemente assistidos juntos (co-viewing)
- Topic clustering (temas semanticamente relacionados)
- Mesmo canal/serie (forte sinal)
- Session continuation (videos que manteem o viewer na plataforma)

**Implicacao**: Playlists e series se beneficiam enormemente aqui. Se alguem assiste "Ciencia em 5 Min #4", o proximo sugerido deve ser o #5. Nomear series de forma consistente ajuda.

### 3. YouTube Search
**O que mostra**: Resultados para busca ativa do viewer.
**Sinais principais**:
- Relevancia de metadata (titulo, descricao, tags)
- Watch time e retencao do video (qualidade)
- Channel authority no topico
- Freshness para buscas trending

**Implicacao**: Videos Help sao criados especificamente para Search. Keyword no titulo, descricao rica, timestamps/capitulos. Responder a pergunta exata que o viewer fez.

### 4. Shorts Feed
**O que mostra**: Shorts no feed infinito de scroll.
**Sinais principais**:
- Swipe-away rate (quantos pulam nos primeiros 2-3s)
- Loop/replay rate (quantos reassistem)
- Engagement (likes, comments, shares)
- Viewer history (topicos de interesse)

**Implicacao**: Os primeiros 2 segundos decidem tudo. Hook visual imediato. Shorts que geram replay (loop no final conectando com inicio) performam melhor.

### 5. Subscriptions
**O que mostra**: Videos de canais inscritos, em ordem cronologica.
**Sinais principais**:
- Recencia (mais recente primeiro)
- Bell notifications (quem ativou o sino)
- Historico de engagement com o canal

**Implicacao**: Consistencia e crucial. Se o viewer espera video na segunda e quarta, publicar nesses dias. Inconsistencia reduz o engagement de subscribers.

---

## Modelo de Satisfacao (Satisfaction-Weighted Discovery)

Em 2025, YouTube migrou de "quanto tempo assistiu" para "quao satisfeito ficou". Sinais de satisfacao:

### Sinais Positivos
- Assistir ate o final (completion rate)
- Like apos assistir
- Comentario positivo
- Compartilhar
- Adicionar a playlist
- Voltar ao canal depois
- Responder "sim" em survey de satisfacao do YouTube

### Sinais Negativos
- Clicar e sair rapidamente (high bounce)
- "Not interested" ou "Don't recommend"
- Comentario negativo/frustrado
- Nao retornar ao canal

### O que isso Significa na Pratica
- Video de 8 min assistido 100% com like > video de 25 min assistido 40%
- Thumbnails clickbait com alta CTR MAS baixa retencao sao penalizados
- Qualidade > quantidade. Melhor publicar 2 videos excelentes que 5 mediocres
- Comentarios genuinos importam mais que nunca

---

## Sentiment Modeling (Novo em 2025-2026)

YouTube agora analisa o tom dos comentarios para avaliar satisfacao:
- Comentarios positivos e construtivos = sinal positivo
- Comentarios negativos, frustrados, "clickbait" = sinal negativo
- YouTube coleta milhoes de respostas de survey para calibrar

**Implicacao para Douravita**: Estimular comentarios genuinos e especificos, nao genericos. Em vez de "comenta ai", pergunte algo que gere resposta real: "Qual exercicio voce tem mais dificuldade?"

---

## Freshness e Velocidade Inicial

### Primeiras 24-48 Horas
- YouTube testa o video com uma amostra de viewers (subscribers + Home)
- CTR e retencao nessas primeiras horas determinam se o video sera amplificado
- Por isso, horario de publicacao importa (quando a audiencia esta online)

### Evergreen vs Trending
- Videos Help (SEO) crescem lentamente mas acumulam views ao longo de meses/anos
- Videos Hub (series) tem pico inicial e depois estabilizam
- Videos Hero tem pico alto e rapido, depois declinam

### Horarios para Publico 55+ Brasil
- **Melhor**: 9h-11h (manha) e 19h-21h (noite)
- **Evitar**: madrugada e horario comercial intenso
- **Testar**: publicar em horarios diferentes e comparar CTR das primeiras 2h

---

## Channel Authority

YouTube atribui "autoridade" por topico a cada canal:
- Canais que consistentemente publicam sobre creatina ganham autoridade em "creatina"
- Autoridade melhora ranking em Search e Suggested para aquele topico
- Diversificar demais (falar de tudo) dilui autoridade
- Por isso os 4 Pilares Douravita devem ser respeitados: foco no nicho

---

## Resumo: Checklist Algoritmo

Antes de publicar, confirme que o video tem:
- [ ] Thumb + titulo com CTR potencial alto (testado em miniatura mobile)
- [ ] Conteudo que entrega a promessa do titulo (evita clickbait penalty)
- [ ] Hook nos primeiros 5s (reduz bounce)
- [ ] Retencao engenheirada (re-hooks, mudancas visuais, payoffs)
- [ ] Pergunta/CTA que gera comentario genuino
- [ ] Metadata otimizada (titulo, descricao, tags, timestamps)
- [ ] Publicado no horario certo para a audiencia
- [ ] Na playlist correta (alimenta Suggested)
