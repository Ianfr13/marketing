#!/usr/bin/env python3
"""Build a self-contained HTML gallery of all creatina creatives (base64-embedded)."""
import base64, pathlib, html

BASE = pathlib.Path(__file__).resolve().parent
OUT = BASE / "galeria-creatina.html"

OFFER = "Compre 1, Leve 2 — De R$ 380 por R$ 247 · Frete grátis · Garantia 180 dias · 100% pureza Eurofins"

# (slug, title, aspect, estilo/referência, grupo)
CARDS = [
    ("creatina-sem-milagre", "SEM MILAGRE, SÓ CIÊNCIA", "4:5", 'Estilo "No Fads, Just Facts"', "Educação / Ângulo"),
    ("creatina-timeline-30dias", "Jornada de 30 dias", "1:1", 'Estilo timeline "7 dias"', "Educação / Ângulo"),
    ("creatina-3-mentiras", "3 mentiras sobre a creatina", "1:1", 'Estilo "3 Reasons… SCAM!"', "Educação / Ângulo"),
    ("creatina-historia-alice", "Como recuperei minha força aos 54", "4:5", "Antes/depois (fotos reais)", "Prova / Oferta"),
    ("creatina-garantia-ou-dinheiro", "Mais força ou seu dinheiro de volta", "1:1", "Garantia + urgência", "Prova / Oferta"),
    ("creatina-ultima-chance", "Última chance — value stack", "4:5", "Stack de oferta", "Prova / Oferta"),
    ("creatina-carta-fundador", "Carta do fundador (Ian Francio)", "4:5", "Founder letter", "Prova / Oferta"),
    ("creatina-carta-manuscrita", "Carta de uma amiga (manuscrita)", "4:5", "Carta manuscrita / peer", "Prova / Oferta"),
    ("creatina-callouts", "Callouts de benefício", "1:1", "Infográfico anotado", "Educação / Ângulo"),
    ("creatina-antes-de-gastar", "Antes de gastar, experimente isso", "1:1", "Lista de problemas → solução", "Educação / Ângulo"),
    ("creatina-por-que-nao-funciona", "Por que sua creatina não funciona", "4:5", "Dark / pureza Eurofins", "Educação / Ângulo"),
    ("creatina-nao-e-da-idade", "Não é da idade. É perda de músculo.", "4:5", "3D clay / reframe de sintomas", "Educação / Ângulo"),
    ("creatina-reclame-aqui", "Por favor, NÃO compre… (Reclame Aqui)", "4:5", "Reverse psychology / review", "Memes / UGC"),
    ("creatina-meme-barbie", "Eu depois de 21 dias…", "4:5", "Meme caption", "Memes / UGC"),
    ("creatina-palma-camera", "10 anos sem energia… acabou", "1:1", "UGC selfie / palma", "Memes / UGC"),
    ("creatina-comic-tereza", "Não seja a Tereza", "4:5", "Tirinha stick-figure", "Memes / UGC"),
    ("creatina-pedido-desculpas", "Pedido oficial de desculpas", "1:1", "Carta de desculpa (humor)", "Memes / UGC"),
]

def b64(slug):
    p = BASE / slug / f"{slug}-v1.png"
    return base64.b64encode(p.read_bytes()).decode()

groups = {}
for slug, title, ar, estilo, grupo in CARDS:
    groups.setdefault(grupo, []).append((slug, title, ar, estilo))

cards_html = []
for grupo in ["Prova / Oferta", "Educação / Ângulo", "Memes / UGC"]:
    cards_html.append(f'<h2 class="grp">{html.escape(grupo)} <span>({len(groups[grupo])})</span></h2><div class="grid">')
    for slug, title, ar, estilo in groups[grupo]:
        data = b64(slug)
        cards_html.append(f'''
      <figure class="card">
        <div class="imgwrap"><img loading="lazy" src="data:image/png;base64,{data}" alt="{html.escape(title)}"></div>
        <figcaption>
          <div class="badges"><span class="ar">{html.escape(ar)}</span><span class="est">{html.escape(estilo)}</span></div>
          <h3>{html.escape(title)}</h3>
          <code>{html.escape(slug)}</code>
        </figcaption>
      </figure>''')
    cards_html.append('</div>')

DOC = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Galeria de Criativos — Creatina DouraVita</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700;800&display=swap" rel="stylesheet">
<style>
  :root{{--violet:#5A4B99;--gold:#F1B82C;--ink:#1d1d1b;--cream:#F4EEE2;}}
  *{{box-sizing:border-box}}
  body{{margin:0;font-family:Sora,system-ui,sans-serif;color:var(--ink);background:var(--cream)}}
  header{{background:#fff;border-bottom:3px solid var(--violet);padding:28px 24px;text-align:center}}
  header h1{{margin:0 0 6px;font-size:clamp(22px,4vw,34px);font-weight:800}}
  header h1 .ast{{color:var(--gold)}}
  header p.sub{{margin:0 0 14px;color:#6b6b6b;font-weight:500}}
  .offer{{display:inline-block;background:var(--violet);color:#fff;padding:9px 16px;border-radius:999px;font-size:13px;font-weight:600}}
  main{{max-width:1240px;margin:0 auto;padding:24px 18px 60px}}
  .intro{{color:#555;font-size:14px;max-width:760px;margin:6px auto 26px;text-align:center;line-height:1.5}}
  h2.grp{{font-size:15px;text-transform:uppercase;letter-spacing:.08em;color:var(--violet);border-bottom:1px solid #e3dccb;padding-bottom:8px;margin:34px 0 18px}}
  h2.grp span{{color:#b3a98f;font-weight:600}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:20px}}
  .card{{margin:0;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 4px 18px rgba(40,30,80,.08);transition:transform .15s,box-shadow .15s}}
  .card:hover{{transform:translateY(-4px);box-shadow:0 10px 28px rgba(40,30,80,.16)}}
  .imgwrap{{background:#efeae0;display:flex;align-items:center;justify-content:center}}
  .imgwrap img{{width:100%;height:auto;display:block;cursor:zoom-in}}
  figcaption{{padding:14px 16px 16px}}
  .badges{{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:8px}}
  .badges span{{font-size:11px;font-weight:600;padding:3px 9px;border-radius:999px}}
  .badges .ar{{background:var(--gold);color:#3a2d00}}
  .badges .est{{background:#efeafc;color:var(--violet)}}
  figcaption h3{{margin:0 0 6px;font-size:16px;font-weight:700;line-height:1.25}}
  figcaption code{{font-size:11px;color:#9a9a9a}}
  footer{{max-width:1240px;margin:0 auto;padding:22px 18px 60px;color:#777;font-size:12.5px;line-height:1.6;border-top:1px solid #e3dccb}}
  footer b{{color:var(--violet)}}
  /* lightbox */
  #lb{{position:fixed;inset:0;background:rgba(20,14,40,.92);display:none;align-items:center;justify-content:center;padding:20px;z-index:50;cursor:zoom-out}}
  #lb img{{max-width:100%;max-height:100%;border-radius:10px;box-shadow:0 20px 60px rgba(0,0,0,.5)}}
  #lb.open{{display:flex}}
</style>
</head>
<body>
<header>
  <h1>Galeria de Criativos — Creatina DouraVita<span class="ast">*</span></h1>
  <p class="sub">16 anúncios estáticos · mulheres 50+ · réplicas de referências virais</p>
  <span class="offer">{html.escape(OFFER)}</span>
</header>
<main>
  <p class="intro">Gerados com Nano Banana Pro a partir do pote real + provas do site (100% pureza Eurofins, 4.9★/11.842 mulheres). Clique em qualquer peça para ampliar.</p>
  {''.join(cards_html)}
</main>
<footer>
  <p><b>⚠️ Compliance (revisar antes de subir no Meta):</b> a peça <i>Reclame Aqui</i> simula a marca da plataforma + review estilizado (risco de marca/CONAR/CDC — trocar por reviews reais). Antes/depois e claims fortes ("metabolismo +32%", "+352% foco") vêm do site mas devem ser validados com ANVISA/CONAR/política do Meta. Escassez ("82% vendido", "termina hoje") deve refletir estoque real.</p>
  <p>Douravita · {len(CARDS)} peças · v1 · 2026-05-28</p>
</footer>
<div id="lb"><img alt=""></div>
<script>
  const lb=document.getElementById('lb'),lbi=lb.querySelector('img');
  document.querySelectorAll('.imgwrap img').forEach(i=>i.addEventListener('click',()=>{{lbi.src=i.src;lb.classList.add('open')}}));
  lb.addEventListener('click',()=>lb.classList.remove('open'));
  document.addEventListener('keydown',e=>{{if(e.key==='Escape')lb.classList.remove('open')}});
</script>
</body>
</html>'''

OUT.write_text(DOC, encoding="utf-8")
kb = OUT.stat().st_size // 1024
print(f"wrote {OUT} ({kb} KB, {len(CARDS)} creatives)")
