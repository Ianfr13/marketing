# Fontes âncora — classic sales letters

## Primárias (browse + scrape)

| URL | Conteúdo |
|-----|----------|
| https://swiped.co/classics/ | ~153 clássicos; filtro autor/nicho |
| https://swiped.co/types/sales-letter/ | Sales letters (clássicas + modernas) |
| https://swiped.co/person/{slug}/ | Hub por autor |
| https://www.thegaryhalbertletter.com/ | Newsletters + estratégia Halbert |
| https://robpalmer.com/blog/sales-letter-examples | Breakdown de 7 letters |
| https://bmswipefile.com/library/ | Library DR (checar paywall) |

## Secundárias

| URL | Uso |
|-----|-----|
| archive.org | Swipes PDF históricos (Makepeace, etc.) — verificar legibilidade |
| Warrior Forum / Reddit r/copywriting | Discussões + links para textos |
| gameofconversions.com etc. | Breakdowns (validar trechos) |

## Firecrawl workflow

```bash
mkdir -p .firecrawl/classic-swipes

# 1) Discover
firecrawl search "Eugene Schwartz Boardroom sales letter" --limit 5 \
  -o .firecrawl/classic-swipes/search-schwartz.json --json

# 2) Person hub
firecrawl scrape "https://swiped.co/person/eugene-schwartz/" \
  -o .firecrawl/classic-swipes/schwartz-hub.md

# 3) Piece page
firecrawl scrape "https://swiped.co/file/boardroom-reports-eugene-schwartz/" \
  -o .firecrawl/classic-swipes/boardroom.md

# 4) Full text if linked elsewhere
firecrawl scrape "<full-text-url>" -o .firecrawl/classic-swipes/boardroom-text.md
```

**Nota:** muitas páginas swiped.co mostram **imagem** da carta + study.  
Se o scrape não trouxer o body da carta, use o study + segunda fonte de texto.

## O que NÃO é fonte de clássicos

- SwipeFlow — VSLs de mercado atual (outra skill)  
- Bibliotecas de ads Meta/TikTok modernas  
