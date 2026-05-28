#!/usr/bin/env python3
"""Build a LIGHT self-contained HTML gallery (resized JPEG thumbs, base64)."""
import base64, io, pathlib, html
from PIL import Image

BASE = pathlib.Path(__file__).resolve().parent
OUT = BASE / "galeria-creatina-leve.html"
MAXEDGE = 760
Q = 72

OFFER = "Compre 1, Leve 2 — De R$ 380 por R$ 247 · Frete grátis · Garantia 180 dias · 100% pureza Eurofins"

CARDS = [
    ("creatina-historia-alice", "Como recuperei minha força aos 54", "4:5", "Antes/depois (fotos reais)", "Prova / Oferta"),
    ("creatina-garantia-ou-dinheiro", "Mais força ou seu dinheiro de volta", "1:1", "Garantia + urgência", "Prova / Oferta"),
    ("creatina-ultima-chance", "Última chance — value stack", "4:5", "Stack de oferta", "Prova / Oferta"),
    ("creatina-carta-fundador", "Carta do fundador (Ian Francio)", "4:5", "Founder letter", "Prova / Oferta"),
    ("creatina-pedido-desculpas", "Pedido oficial de desculpas", "1:1", "Carta de desculpa (humor)", "Prova / Oferta"),
    ("creatina-carta-manuscrita", "Carta de uma amiga (manuscrita)", "4:5", "Carta manuscrita / peer", "Prova / Oferta"),
    ("creatina-sem-milagre", "SEM MILAGRE, SÓ CIÊNCIA", "4:5", 'Estilo "No Fads, Just Facts"', "Educação / Ângulo"),
    ("creatina-timeline-30dias", "Jornada de 30 dias", "1:1", 'Estilo timeline "7 dias"', "Educação / Ângulo"),
    ("creatina-3-mentiras", "3 mentiras sobre a creatina", "1:1", 'Estilo "3 Reasons… SCAM!"', "Educação / Ângulo"),
    ("creatina-callouts", "Callouts de benefício", "1:1", "Infográfico anotado", "Educação / Ângulo"),
    ("creatina-antes-de-gastar", "Antes de gastar, experimente isso", "1:1", "Lista de problemas → solução", "Educação / Ângulo"),
    ("creatina-por-que-nao-funciona", "Por que sua creatina não funciona", "4:5", "Dark / pureza Eurofins", "Educação / Ângulo"),
    ("creatina-nao-e-da-idade", "Não é da idade. É perda de músculo.", "4:5", "3D clay / reframe", "Educação / Ângulo"),
    ("creatina-reclame-aqui", "Por favor, NÃO compre… (Reclame Aqui)", "4:5", "Reverse psychology / review", "Memes / UGC"),
    ("creatina-meme-barbie", "Eu depois de 21 dias…", "4:5", "Meme caption", "Memes / UGC"),
    ("creatina-palma-camera", "10 anos sem energia… acabou", "1:1", "UGC selfie / palma", "Memes / UGC"),
    ("creatina-comic-tereza", "Não seja a Tereza", "4:5", "Tirinha stick-figure", "Memes / UGC"),
]

def thumb_b64(slug):
    p = BASE / slug / f"{slug}-v1.png"
    im = Image.open(p).convert("RGB")
    im.thumbnail((MAXEDGE, MAXEDGE), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=Q, optimize=True)
    return base64.b64encode(buf.getvalue()).decode()

groups = {}
for slug, title, ar, estilo, grupo in CARDS:
    groups.setdefault(grupo, []).append((slug, title, ar, estilo))

parts = []
for grupo in ["Prova / Oferta", "Educação / Ângulo", "Memes / UGC"]:
    parts.append(f'<h2 class="grp">{html.escape(grupo)} <span>({len(groups[grupo])})</span></h2><div class="grid">')
    for slug, title, ar, estilo in groups[grupo]:
        parts.append(f'''
      <figure class="card">
        <div class="imgwrap"><img loading="lazy" src="data:image/jpeg;base64,{thumb_b64(slug)}" alt="{html.escape(title)}"></div>
        <figcaption>
          <div class="badges"><span class="ar">{html.escape(ar)}</span><span class="est">{html.escape(estilo)}</span></div>
          <h3>{html.escape(title)}</h3>
        </figcaption>
      </figure>''')
    parts.append('</div>')

DOC = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Galeria — Creatina DouraVita</title>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
 :root{{--violet:#5A4B99;--gold:#F1B82C;--ink:#1d1d1b;--cream:#F4EEE2}}
 *{{box-sizing:border-box}} body{{margin:0;font-family:Sora,system-ui,sans-serif;color:var(--ink);background:var(--cream)}}
 header{{background:#fff;border-bottom:3px solid var(--violet);padding:24px 18px;text-align:center}}
 header h1{{margin:0 0 6px;font-size:clamp(20px,4vw,30px);font-weight:800}} header h1 .a{{color:var(--gold)}}
 header p{{margin:0 0 12px;color:#6b6b6b}}
 .offer{{display:inline-block;background:var(--violet);color:#fff;padding:8px 15px;border-radius:999px;font-size:12.5px;font-weight:600}}
 main{{max-width:1180px;margin:0 auto;padding:20px 16px 50px}}
 h2.grp{{font-size:14px;text-transform:uppercase;letter-spacing:.08em;color:var(--violet);border-bottom:1px solid #e3dccb;padding-bottom:8px;margin:30px 0 16px}}
 h2.grp span{{color:#b3a98f}}
 .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}}
 .card{{margin:0;background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 4px 16px rgba(40,30,80,.08)}}
 .imgwrap{{background:#efeae0}} .imgwrap img{{width:100%;height:auto;display:block;cursor:zoom-in}}
 figcaption{{padding:12px 14px 14px}}
 .badges{{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:7px}}
 .badges span{{font-size:10.5px;font-weight:600;padding:3px 8px;border-radius:999px}}
 .badges .ar{{background:var(--gold);color:#3a2d00}} .badges .est{{background:#efeafc;color:var(--violet)}}
 figcaption h3{{margin:0;font-size:15px;font-weight:700;line-height:1.25}}
 footer{{max-width:1180px;margin:0 auto;padding:18px 16px 50px;color:#777;font-size:12px;line-height:1.6;border-top:1px solid #e3dccb}}
 footer b{{color:var(--violet)}}
 #lb{{position:fixed;inset:0;background:rgba(20,14,40,.92);display:none;align-items:center;justify-content:center;padding:20px;z-index:50;cursor:zoom-out}}
 #lb img{{max-width:100%;max-height:100%;border-radius:10px}} #lb.open{{display:flex}}
</style></head><body>
<header>
 <h1>Galeria de Criativos — Creatina DouraVita<span class="a">*</span></h1>
 <p>16 anúncios estáticos · mulheres 50+ · réplicas de referências virais</p>
 <span class="offer">{html.escape(OFFER)}</span>
</header>
<main>{''.join(parts)}</main>
<footer><p><b>⚠️ Compliance:</b> a peça Reclame Aqui simula a plataforma + review estilizado (trocar por reviews reais). Claims fortes e escassez vêm do site — validar com ANVISA/CONAR/Meta. Versão leve (thumbs); arte final em alta no repositório.</p></footer>
<div id="lb"><img alt=""></div>
<script>
 const lb=document.getElementById('lb'),i=lb.querySelector('img');
 document.querySelectorAll('.imgwrap img').forEach(x=>x.onclick=()=>{{i.src=x.src;lb.classList.add('open')}});
 lb.onclick=()=>lb.classList.remove('open');
</script></body></html>'''

OUT.write_text(DOC, encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size//1024} KB)")
