# Voz do Cliente — comentários reais do YouTube (VoC primária)

Fonte **nº 1 de gente real** para persona/avatar. Personas não se inventam:
saem da boca do público. O YouTube é onde o avatar 55+ fala solto sobre dor,
tentativa frustrada e desejo — em vídeos de **nicho**, não nos nossos.

Roda **antes** de Persona + Ângulo (Step 5.5). Alimenta as frases literais
`+ fonte` que aquela etapa exige.

Motor: Apify (2 actors, via MCP `apify`). Sem token no repo — Agent Vault injeta
`APIFY_TOKEN` no proxy.

## Fluxo (3 movimentos)

```
searchQueries do nicho  → streamers/youtube-scraper       → lista de vídeos (URLs)
escolher onde o avatar fala → filtra URLs                 → 6–12 vídeos certos
essas URLs               → streamers/youtube-comments-scraper → comentários crus
                         → clusterizar em linguagem de avatar → .offer/<oferta>/briefing/voz-do-cliente-[nicho].md
```

## 1) Achar os vídeos do nicho — `streamers/youtube-scraper`

Busca por termo, devolve vídeos. Input mínimo:

```json
{ "searchQueries": ["dor no joelho ao subir escada", "não consigo levantar do chão sozinho", "creatina para idoso"],
  "maxResults": 15, "maxResultsShorts": 0 }
```

Monte `searchQueries` a partir de:
- **a dor literal** do avatar ("travado ao levantar", "joelho estala na escada")
- **a aspiração** ("voltar a subir escada", "levantar do chão sem apoio")
- **a solução que ele já tenta** ("exercício para joelho em casa", "pilates na parede")
- **o concorrente / categoria** (nome do produto rival, "colágeno para articulação")
- **review / opinião** ("[produto] funciona mesmo", "[categoria] vale a pena")

Onde o avatar fala de verdade: canais de **fisioterapeuta, médico, educador físico,
review de produto, depoimento**. Evite os nossos próprios vídeos e institucionais —
ali o comentário é fã, não avatar frio.

## 2) Puxar os comentários — `streamers/youtube-comments-scraper`

`startUrls` = as URLs escolhidas. Duas passadas por vídeo:

```json
{ "startUrls": [{ "url": "https://www.youtube.com/watch?v=..." }],
  "maxComments": 100, "sortCommentsBy": "TOP" }
```

- **`sortCommentsBy: "TOP"`** — os que mais ressoam (dor/desejo com muito like = padrão de mercado).
- **`sortCommentsBy: "NEWEST_FIRST"`** — linguagem atual, objeções recentes.
- `maxComments` 50–150 por vídeo costuma bastar; mais que isso vira ruído.

## 3) Clusterizar em linguagem de avatar

Não cole comentário cru no brief. Agrupe o que apareceu **repetido** em baldes.
Cada item guarda a **frase literal + fonte** (URL do vídeo). Um balde vazio fica
vazio — não invente para preencher.

| Balde | O que capturar | Vira o quê no funil |
|-------|----------------|---------------------|
| **Dores** | como ele descreve o problema, nas palavras dele | estado atual da persona · UMP |
| **Desejos** | o que ele diz que quer de volta | dream outcome · aspiração do ângulo |
| **Objeções / ceticismo** | "já tentei e não deu", "será que funciona na minha idade" | objeções do brief · reason-why |
| **Já tentou e falhou** | soluções anteriores que frustraram | custo da inação · diferenciação |
| **Linguagem/frases exatas** | expressões, gírias, metáforas dele | hooks · UMS · nome chiclete |
| **Gatilhos** | o momento em que decidiu agir (neto, tombo, viagem) | gatilho de compra da persona |

## Travas (não relaxar)

- **Verdade com fonte:** toda frase que entra no doc tem a **URL do vídeo** como
  fonte. Sem fonte real → `[A CONFIRMAR]`, nunca frase fabricada.
- **Sem PII:** guarde a **frase + URL do vídeo**. Não colete nem grave nome real,
  @handle pessoal, e-mail ou foto do comentarista. Padrão de mercado ≠ dossiê de pessoa.
- **Framing de vitalidade:** ao clusterizar, o desejo se traduz em
  **benefício/aspiração** (voltar a subir escada), nunca em "você é velho/incapaz".
- **Nicho, não fã:** comentário em vídeo institucional nosso é viés. Priorize
  vídeos de terceiros do nicho.

## Saída

Salvar `.offer/<oferta>/briefing/voz-do-cliente-[nicho].md` com os 6 baldes preenchidos
(frase + URL). Esse doc é a **fonte** das frases literais em
[persona-angulo.md](persona-angulo.md) e das URLs no brief final.

Cross-ref: [research-playbook.md](research-playbook.md) · [persona-angulo.md](persona-angulo.md)
