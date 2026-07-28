#!/usr/bin/env python3
"""Busca referências de criativo estático no GetHookd (passo 1 do /ads).

Faz o que a instrução em prosa não garantia: duas geos separadas, retry no 504,
dedup por id, campos normalizados e ranking por cobertura do público-alvo.

Uso:
    export GETHOOKD_MCP_TOKEN=...
    python3 ads_search.py --br "dor nas articulacoes idosos" \\
                          --us "joint pain seniors mobility" \\
                          --idade 55-70 --limit 20 \\
                          --out .offer/<oferta>/briefing/ads [--baixar]
    python3 ads_search.py --selfcheck

Filtros do lado do servidor (os mesmos do Studio):
    --ranking impressions|run_time|duplication|custom   Ad Rank
    --percentil 50            só o Top-X% (só vale junto com --ranking)
    --pesos imp,run,dup       com --ranking custom; tem que somar 100
    --score winning,optimized testing=1-40 scaling=41-60 growing=61-80
                              optimized=81-90 winning=91+
    --faixas 55-64,65         age_audience (buckets: 13-17 18-24 25-34 35-44
                              45-54 55-64 65) — filtra no servidor
    --ativos                  status=active     --min-dias 30   run_time
    --por-marca 2             no máx. N por marca               --colapsar
    --filtro chave=valor      qualquer outro parâmetro de search_ads (repetível)

Escreve `<out>/banco-referencias.json` e, com `--baixar`, as imagens em
`<out>/refs/<id>.jpg`. Imprime a tabela ranqueada.

ponytail: fala MCP por HTTP direto (urllib) em vez de subir cliente MCP — são
duas chamadas JSON-RPC. Só leitura: nunca toca board/swipefile/brand_profile.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

SVC = "offer-copy/ads_search"
URL = "https://app.gethookd.ai/api/mcp/v1"
TENTATIVAS = 4          # 504 é intermitente nessa API (pior nas queries lentas)
ESPERA = 3              # base do backoff exponencial: 3s, 6s, 12s
# 4xx de cliente: retry não muda o resultado. 408/429 são transitórios.
_4XX_TRANSITORIO = frozenset({408, 429})
# causa provável pro operador — sem token, sem header, sem URL
_CAUSA_4XX = {
    400: "request inválido (HTTP 400)",
    401: "token inválido ou ausente (HTTP 401)",
    403: "sem permissão (HTTP 403)",
    404: "endpoint não encontrado (HTTP 404)",
    422: "payload rejeitado (HTTP 422)",
}


def log(msg, **extra):
    print(json.dumps({"svc": SVC, "msg": msg, **extra}), file=sys.stderr)


def _status_http(err):
    """Status HTTP se o erro carrega um (HTTPError.code); senão None."""
    code = getattr(err, "code", None)
    return code if isinstance(code, int) else None


def _eh_4xx_permanente(err):
    """True = falhar na hora; False = retry (5xx, 408, 429, rede, timeout)."""
    code = _status_http(err)
    if code is None or not (400 <= code < 500):
        return False
    return code not in _4XX_TRANSITORIO


# --- transporte --------------------------------------------------------------

def _post(payload, token, timeout=60):
    req = urllib.request.Request(
        URL, data=json.dumps(payload).encode(),
        headers={"Authorization": f"Bearer {token}",
                 "Content-Type": "application/json",
                 "Accept": "application/json, text/event-stream"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        tipo = (r.headers.get("Content-Type") or "").lower()
        corpo = r.read().decode()
    # SSE só quando o servidor diz que é SSE, e detectando por LINHA: `data: `
    # aparece dentro da copy dos anúncios e antes derrubava a busca inteira
    if "text/event-stream" in tipo:
        eventos = [l[6:] for l in corpo.splitlines() if l.startswith("data: ")]
        if not eventos:
            raise ValueError("SSE sem nenhum evento data:")
        corpo = eventos[-1]
    return json.loads(corpo)


def _conta_itens_resposta(resposta):
    """Quantidade opaca de itens no payload tools/call — sem vazar o corpo.

    Conta só o len de data[] quando o shape é o da search_ads; outros métodos
    (initialize etc.) devolvem 0. Nunca inspeciona campos de copy/URL.
    """
    if not isinstance(resposta, dict):
        return 0
    resultado = resposta.get("result")
    conteudo = resultado.get("content") if isinstance(resultado, dict) else None
    primeiro = conteudo[0] if isinstance(conteudo, list) and conteudo else None
    texto = primeiro.get("text") if isinstance(primeiro, dict) else None
    if not isinstance(texto, str):
        return 0
    try:
        d = json.loads(texto)
    except json.JSONDecodeError:
        return 0
    dados = d.get("data") if isinstance(d, dict) else None
    return len(dados) if isinstance(dados, list) else 0


def chamar(payload, token, tentativas=TENTATIVAS, espera=ESPERA, post=_post):
    """JSON-RPC com retry. Nunca loga o token."""
    erro = "?"
    for tentativa in range(1, tentativas + 1):
        t0 = time.monotonic()
        try:
            resposta = post(payload, token)
            # sucesso também loga: sem isso some do diagnóstico a chamada que
            # funcionou (método, tentativas gastas, tamanho, latência)
            log("gethookd ok", metodo=payload.get("method"), tentativa=tentativa,
                status="ok", latencia_ms=int((time.monotonic() - t0) * 1000),
                itens=_conta_itens_resposta(resposta))
            return resposta
        except (json.JSONDecodeError, ValueError, UnicodeDecodeError) as err:
            # resposta ilegível não melhora tentando de novo — falhar já, e com
            # o motivo certo (antes virava "504 persistente", diagnóstico errado)
            erro = f"{type(err).__name__}: {err}"
            log("resposta ilegível — sem retry", metodo=payload.get("method"), err=erro)
            raise RuntimeError(f"GetHookd devolveu resposta ilegível: {erro}") from err
        except Exception as err:          # 504, timeout, 4xx, reset e afins
            erro = f"{type(err).__name__}: {err}"
            status = _status_http(err)
            # 400/401/403/…: o servidor entendeu e recusou. Retry gasta ~21s e
            # no fim o geo-handler imprimia "504 persistente" — diagnóstico errado.
            if _eh_4xx_permanente(err):
                causa = _CAUSA_4XX.get(
                    status, f"erro de cliente (HTTP {status})")
                log("erro de cliente — sem retry", metodo=payload.get("method"),
                    tentativa=tentativa, status=status, err=erro)
                raise RuntimeError(f"GetHookd recusou: {causa}") from err
            log("tentativa falhou", metodo=payload.get("method"),
                tentativa=tentativa, err=erro,
                **({"status": status} if status is not None else {}))
            if tentativa < tentativas:
                time.sleep(espera * 2 ** (tentativa - 1))  # 3s, 6s, 12s
    raise RuntimeError(f"GetHookd não respondeu após {tentativas} tentativas: {erro}")


def busca_geo(token, query, geo, limit, post=_post, extra=None):
    """Uma busca de estático numa geo. -> lista de anúncios crus."""
    args = {"query": query, "ad_format": "image", "geo": geo, "limit": limit}
    args.update(extra or {})
    r = chamar({"jsonrpc": "2.0", "id": 9, "method": "tools/call",
                "params": {"name": "search_ads", "arguments": args}},
               token, post=post)
    if not isinstance(r, dict) or "error" in r:
        log("busca recusada", geo=geo,
            err=str(r.get("error") if isinstance(r, dict) else r)[:200])
        return [], None
    # cada nível pode vir null/vazio; antes qualquer um desses estourava e
    # derrubava também a geo que estava funcionando
    resultado = r.get("result")
    conteudo = resultado.get("content") if isinstance(resultado, dict) else None
    primeiro = conteudo[0] if isinstance(conteudo, list) and conteudo else None
    texto = primeiro.get("text") if isinstance(primeiro, dict) else None
    if not isinstance(texto, str):
        log("resposta sem conteúdo utilizável", geo=geo,
            forma=type(texto).__name__)
        return [], None
    try:
        d = json.loads(texto)
    except json.JSONDecodeError:
        log("resposta não-JSON", geo=geo, inicio=texto[:120])
        return [], None
    if not isinstance(d, dict):
        log("payload da busca não é objeto", geo=geo, forma=type(d).__name__)
        return [], None
    creditos = d.get("remaining_credits")
    if d.get("errors"):
        log("API sinalizou errors=true", geo=geo)
        return [], creditos
    dados = d.get("data")
    if dados is None:
        return [], creditos
    if not isinstance(dados, list):
        log("campo data não é lista", geo=geo, forma=type(dados).__name__)
        return [], creditos
    return [a for a in dados if isinstance(a, dict)], creditos


# --- normalização e ranking --------------------------------------------------

def inteiro(valor, default=None):
    """A API já devolveu número como string — nunca confiar no tipo."""
    if isinstance(valor, bool) or valor is None:
        return default
    if isinstance(valor, int):
        return valor
    try:
        return int(float(str(valor).strip()))
    except (TypeError, ValueError):
        return default


def normaliza(ad, geo):
    marca = ad.get("brand") or {}
    if isinstance(marca, (list, tuple)):
        marca = {"name": ", ".join(str(x) for x in marca)}
    elif not isinstance(marca, dict):
        marca = {"name": marca}
    return {
        "id": ad.get("id") or ad.get("ad_id"),
        "geo": geo,
        "marca": marca.get("name") or marca.get("title") or "?",
        "imagem": ad.get("primary_image_url"),
        "fonte": ad.get("share_url"),
        "copy": str(ad.get("body") or "")[:400],
        "cta": ad.get("cta_text") or ad.get("cta_type"),
        "dias_ativo": inteiro(ad.get("days_active"), 0),
        "spend_score": inteiro(ad.get("ad_spend_range_score"), 0),
        "idade_min": inteiro(ad.get("age_audience_min")),
        "idade_max": inteiro(ad.get("age_audience_max")),
    }


def cobertura(ref, alvo):
    """Quanto da faixa-alvo o público do anúncio cobre (0..1). Sem faixa = 0.5."""
    if not alvo:
        return 0.5
    lo, hi = alvo
    a, b = inteiro(ref.get("idade_min")), inteiro(ref.get("idade_max"))
    if a is None or b is None or b < a:
        return 0.5  # não declarou público: nem premia nem pune
    inter = max(0, min(hi, b) - max(lo, a))
    return inter / max(1, hi - lo)


def ranqueia(refs, alvo):
    """Cobertura do público-alvo primeiro; empate por tempo no ar e spend."""
    for r in refs:
        r["cobertura_publico"] = round(cobertura(r, alvo), 2)
    return sorted(refs, key=lambda r: (-r["cobertura_publico"],
                                       -(inteiro(r.get("dias_ativo"), 0)),
                                       -(inteiro(r.get("spend_score"), 0))))


def junta(*conjuntos):
    """Dedup por id preservando a ordem de chegada."""
    visto, saida = set(), []
    for refs in conjuntos:
        for r in refs:
            if r["id"] is None or r["id"] in visto:
                continue
            visto.add(r["id"])
            saida.append(r)
    return saida


# --- I/O ---------------------------------------------------------------------

def baixa_imagens(refs, destino):
    """Salva as imagens pra servirem de `refs/[ID].jpg` no passo 4."""
    destino.mkdir(parents=True, exist_ok=True)
    for r in refs:
        if not r.get("imagem"):
            continue
        # `id` é dado remoto: sem sanitizar, id="../../x" escrevia fora de refs/
        nome = re.sub(r"[^\w-]", "", str(r["id"]))[:60]
        if not nome:
            log("id inutilizável como nome de arquivo", ad_id=str(r["id"])[:40])
            continue
        alvo = destino / f"{nome}.jpg"
        if alvo.is_file():
            r["arquivo"] = str(alvo)
            continue
        try:
            req = urllib.request.Request(str(r["imagem"]),
                                         headers={"User-Agent": "curl/8"})
            with urllib.request.urlopen(req, timeout=60) as resp:
                dados = resp.read()
            # CDN devolve HTML em erro; não gravar lixo com nome .jpg
            if not dados.startswith((b"\xff\xd8\xff", b"\x89PNG", b"RIFF", b"GIF8")):
                log("download não é imagem — descartado", ad_id=nome,
                    inicio=dados[:8].hex())
                continue
            alvo.write_bytes(dados)
            r["arquivo"] = str(alvo)
        except Exception as err:
            log("download da imagem falhou", ad_id=nome, err=f"{type(err).__name__}")


def faixa(texto):
    try:
        lo, hi = (int(n) for n in texto.replace("+", "-99").split("-", 1))
        return (lo, hi)
    except Exception:
        return None


RANKINGS = ("impressions", "run_time", "duplication", "custom")
SCORES = ("testing", "scaling", "growing", "optimized", "winning")
BUCKETS = ("13-17", "18-24", "25-34", "35-44", "45-54", "55-64", "65")


def filtros_servidor(arg, tem, avisa=print):
    """Traduz as flags nos parâmetros de search_ads. -> (dict, erros)."""
    extra, erros = {}, []
    ranking = arg("--ranking")
    if ranking:
        if ranking not in RANKINGS:
            erros.append(f"--ranking {ranking!r} inválido; use {'/'.join(RANKINGS)}")
        else:
            extra["ranking_method"] = ranking
    percentil = arg("--percentil")
    if percentil:
        if not percentil.isdigit() or not 0 <= int(percentil) <= 99:
            erros.append("--percentil precisa ser inteiro 0-99")
        elif not ranking:
            erros.append("--percentil só funciona junto com --ranking (senão é no-op)")
        else:
            extra["percentile_floor"] = int(percentil)
    pesos = arg("--pesos")
    if pesos:
        try:
            imp, run, dup = (int(x) for x in pesos.split(","))
        except Exception:
            erros.append("--pesos precisa ser 'imp,run,dup' (ex.: 60,30,10)")
        else:
            if min(imp, run, dup) < 0 or max(imp, run, dup) > 100:
                erros.append("--pesos: cada peso tem que estar entre 0 e 100")
            elif imp + run + dup != 100:
                erros.append(f"--pesos tem que somar 100, soma {imp + run + dup}")
            elif ranking != "custom":
                erros.append("--pesos só vale com --ranking custom")
            else:
                extra["custom_weights"] = {"impressions": imp, "run_time": run,
                                           "duplication": dup}
    score = arg("--score")
    if score:
        ruins = [s for s in score.split(",") if s.strip() not in SCORES]
        if ruins:
            erros.append(f"--score {ruins} inválido; use {'/'.join(SCORES)}")
        else:
            extra["performance_scores"] = ",".join(s.strip() for s in score.split(","))
    faixas = arg("--faixas")
    if faixas:
        ruins = [f for f in faixas.split(",") if f.strip() not in BUCKETS]
        if ruins:
            erros.append(f"--faixas {ruins} inválido; buckets: {', '.join(BUCKETS)}")
        else:
            extra["age_audience"] = ",".join(f.strip() for f in faixas.split(","))
    if tem("--ativos"):
        extra["status"] = "active"
    if tem("--colapsar"):
        extra["collapse_variants"] = True
    for flag, chave in (("--min-dias", "run_time"),
                        ("--por-marca", "ads_per_brand_limit")):
        valor = arg(flag)
        if valor:
            if not valor.isdigit():
                erros.append(f"{flag} precisa ser inteiro")
            else:
                extra[chave] = int(valor)
    return extra, erros


def main(argv):
    if "--selfcheck" in argv:
        return selfcheck()

    def arg(nome, default=None):
        return next((argv[i + 1] for i, a in enumerate(argv)
                     if a == nome and i + 1 < len(argv)), default)

    extra, erros = filtros_servidor(arg, lambda f: f in argv)
    for par in [argv[i + 1] for i, a in enumerate(argv)
                if a == "--filtro" and i + 1 < len(argv)]:
        if "=" not in par:
            erros.append(f"--filtro {par!r} precisa ser chave=valor")
            continue
        chave, valor = par.split("=", 1)
        chave = chave.strip()
        # reservadas: trocar geo/ad_format por --filtro fazia o JSON rotular a
        # geo errada e a premissa "estático" cair calada
        if chave in ("query", "ad_format", "geo", "limit"):
            erros.append(f"--filtro {chave}=… não é permitido — use --br/--us/"
                         "--limit; `ad_format` é sempre image (é busca de estático)")
        else:
            extra[chave] = int(valor) if valor.isdigit() else valor

    limite_txt = arg("--limit", "20")
    if not str(limite_txt).isdigit() or not 1 <= int(limite_txt) <= 100:
        erros.append("--limit precisa ser inteiro de 1 a 100 (custo é por resultado)")
    idade_txt = arg("--idade")
    alvo = faixa(idade_txt) if idade_txt else None
    if idade_txt and not alvo:
        erros.append(f"--idade {idade_txt!r} inválido — use 55-70 ou 55+")
    if alvo and alvo[0] >= alvo[1]:
        erros.append(f"--idade {idade_txt!r}: o primeiro número tem que ser menor")
    if erros:
        for e in erros:
            print(f"ERRO: {e}")
        return 2

    q_br, q_us = arg("--br"), arg("--us")
    if not (q_br or q_us):
        print(__doc__)
        return 2
    token = os.environ.get("GETHOOKD_MCP_TOKEN")
    if not token:
        print("ERRO: GETHOOKD_MCP_TOKEN não está no env — sem token não há busca.")
        return 1
    limite = int(limite_txt)
    out = Path(arg("--out", "."))
    if out.exists() and not out.is_dir():
        print(f"ERRO: --out {out} existe e não é diretório.")
        return 2

    try:
        chamar({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "offer-copy/ads_search", "version": "1"}}}, token)
    except RuntimeError as err:
        log("handshake falhou", err=str(err))
        print(f"ERRO: não consegui abrir sessão no GetHookd — {err}")
        return 1

    conjuntos, creditos = [], None
    for query, geo in ((q_br, "BR"), (q_us, "US")):
        if not query:
            continue
        # duas buscas de propósito: o filtro `geo` da API é inconsistente —
        # `BR,US` (CSV, como o schema manda) não trouxe o anúncio que `BR`
        # sozinho trouxe. Buscar por geo e juntar é o que não perde peça.
        try:
            crus, restantes = busca_geo(token, query, geo, limite, extra=extra)
        except RuntimeError as err:
            # uma geo fora do ar não invalida a outra — degrada, não aborta.
            # Mensagem real do chamar (token/403/504/…), não "504" genérico.
            log("geo desistiu", geo=geo, err=str(err))
            print(f"{geo}: FALHOU ({err}) — seguindo sem essa geo")
            continue
        creditos = restantes if restantes is not None else creditos
        print(f"{geo}: {len(crus)} resultado(s)")
        conjuntos.append([normaliza(a, geo) for a in crus])

    refs = ranqueia(junta(*conjuntos), alvo)
    if not refs:
        print("Nenhuma referência — troque os termos ou tente de novo (504 é comum).")
        return 1
    if "--baixar" in argv:
        baixa_imagens(refs, out / "refs")

    payload = {"alvo_idade": alvo, "creditos_restantes": creditos, "refs": refs}
    destino = out / "banco-referencias.json"
    # Depois de gastar crédito de API, falha de disco/permissão tem que logar
    # estruturado e sair != 0 — traceback cru não comunica (regra de I/O).
    if _grava_banco(payload, destino) != 0:
        return 1

    print(f"\n{'cob':>4} {'dias':>5} {'idade':>7}  {'geo':<3} marca")
    for r in refs:
        idade = (f"{r['idade_min']}-{r['idade_max']}"
                 if isinstance(r["idade_min"], int) else "?")
        print(f"{r['cobertura_publico']:>4} {r['dias_ativo']:>5} {idade:>7}  "
              f"{r['geo']:<3} {str(r['marca'])[:40]}")
    print(f"\n{len(refs)} referência(s) → {destino}"
          + (f" · créditos restantes: {creditos}" if creditos is not None else ""))
    if alvo:
        fracas = [r for r in refs if r["cobertura_publico"] < 0.3]
        if fracas:
            print(f"AVISO: {len(fracas)} referência(s) com público longe de "
                  f"{alvo[0]}-{alvo[1]} — estrutura pode não servir ao avatar.")
    return 0


def _grava_banco(payload, destino):
    """Grava banco-referencias.json. 0 = ok, 1 = OSError (logado, sem secret)."""
    destino = Path(destino)
    try:
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        return 0
    except OSError as err:
        # path opaco (só nome), sem token/URL — disco cheio ou permissão
        log("falha ao gravar banco-referencias",
            err=f"{type(err).__name__}: {err}",
            arquivo=destino.name)
        print(f"ERRO: não consegui gravar {destino} — {err}")
        return 1


# --- self-check --------------------------------------------------------------

def selfcheck():
    def resposta(ads, errors=False, creditos=59.5):
        return {"result": {"content": [{"text": json.dumps(
            {"data": ads, "errors": errors, "remaining_credits": creditos})}]}}

    cru = {"id": 1, "brand": {"name": "Marca A"}, "primary_image_url": "u",
           "share_url": "s", "body": "texto", "cta_text": "Saiba mais",
           "days_active": 30, "ad_spend_range_score": 2,
           "age_audience_min": 55, "age_audience_max": 70}
    n = normaliza(cru, "BR")
    assert n["marca"] == "Marca A" and n["geo"] == "BR" and n["dias_ativo"] == 30, n
    assert normaliza({"id": 2, "brand": "Texto Puro"}, "US")["marca"] == "Texto Puro"

    # cobertura: exata=1, metade≈0.5, fora=0, sem faixa=0.5
    assert cobertura(n, (55, 70)) == 1.0
    assert cobertura({"idade_min": 55, "idade_max": 62}, (55, 70)) == 0.4666666666666667
    assert cobertura({"idade_min": 18, "idade_max": 30}, (55, 70)) == 0.0
    assert cobertura({"idade_min": None, "idade_max": None}, (55, 70)) == 0.5
    assert cobertura({"idade_min": 70, "idade_max": 55}, (55, 70)) == 0.5  # invertido
    assert cobertura(n, None) == 0.5

    # dedup entre as duas geos, ordem preservada, id None descartado
    a = [{"id": 1}, {"id": 2}, {"id": None}]
    b = [{"id": 2}, {"id": 3}]
    assert [r["id"] for r in junta(a, b)] == [1, 2, 3]

    # ranking: cobertura manda; empate resolve por dias_ativo
    refs = ranqueia([
        {"id": 1, "idade_min": 18, "idade_max": 30, "dias_ativo": 900, "spend_score": 9},
        {"id": 2, "idade_min": 55, "idade_max": 70, "dias_ativo": 10, "spend_score": 0},
        {"id": 3, "idade_min": 55, "idade_max": 70, "dias_ativo": 99, "spend_score": 0},
    ], (55, 70))
    assert [r["id"] for r in refs] == [3, 2, 1], refs

    # retry: falha 2x e acerta na 3ª, sem estourar
    estado = {"n": 0}
    def instavel(payload, token):
        estado["n"] += 1
        if estado["n"] < 3:
            raise urllib.error.HTTPError("u", 504, "Gateway Timeout", {}, None)
        return resposta([cru])
    ads, creditos = busca_geo("tok", "q", "BR", 5, post=instavel)
    assert estado["n"] == 3 and len(ads) == 1 and creditos == 59.5, (estado, ads)

    # caminho de sucesso também emite log estruturado (não só a falha) —
    # sem isso o ciclo de vida da chamada que funciona some do diagnóstico
    import contextlib, io as _io
    token_secreto = "gh_secret_token_NUNCA_no_log_xyz"
    payload_ok = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                  "params": {"name": "search_ads", "arguments": {"query": "q"}}}
    def post_ok(payload, token):
        return resposta([cru, dict(cru, id=2)])
    buf = _io.StringIO()
    with contextlib.redirect_stderr(buf):
        out = chamar(payload_ok, token_secreto, post=post_ok)
    assert out and "result" in out, out
    linhas_log = [ln for ln in buf.getvalue().splitlines() if ln.strip()]
    assert linhas_log, "sucesso sem log estruturado em stderr"
    eventos = [json.loads(ln) for ln in linhas_log]
    ok = next((e for e in eventos if e.get("svc") == SVC
               and "falh" not in (e.get("msg") or "").lower()
               and "ileg" not in (e.get("msg") or "").lower()), None)
    assert ok is not None, eventos
    # campos úteis e opacos
    assert ok.get("metodo") == "tools/call", ok
    assert ok.get("tentativa") == 1, ok
    assert ok.get("status") in (200, "ok", "sucesso"), ok
    assert isinstance(ok.get("latencia_ms"), (int, float)) and ok["latencia_ms"] >= 0, ok
    assert ok.get("itens") == 2, ok  # 2 ads no data[]
    # PROIBIDO: token, auth, corpo da resposta
    blob = json.dumps(ok, ensure_ascii=False)
    assert token_secreto not in blob
    assert "Authorization" not in blob and "Bearer" not in blob
    assert "primary_image_url" not in blob and '"body"' not in blob
    assert "texto" not in blob  # corpo do anúncio não vaza

    # esgotou as tentativas -> erro explícito, não silêncio
    def morto(payload, token):
        raise urllib.error.HTTPError("u", 504, "Gateway Timeout", {}, None)
    try:
        busca_geo("tok", "q", "BR", 5, post=morto)
        raise AssertionError("deveria ter levantado")
    except RuntimeError as err:
        assert "não respondeu" in str(err), err

    # errors=true da API não vira resultado falso
    ads, _ = busca_geo("tok", "q", "BR", 5, post=lambda p, t: resposta([cru], errors=True))
    assert ads == []
    # resposta não-JSON também não quebra
    ads, _ = busca_geo("tok", "q", "BR", 5,
                       post=lambda p, t: {"result": {"content": [{"text": "<html>"}]}})
    assert ads == []
    # erro JSON-RPC
    ads, _ = busca_geo("tok", "q", "BR", 5, post=lambda p, t: {"error": {"code": -1}})
    assert ads == []

    assert faixa("55-70") == (55, 70) and faixa("55+") == (55, 99)
    assert faixa("") is None and faixa("abacaxi") is None

    # --- filtros de servidor (o "ranking do Studio") ---
    def fs(flags):
        def arg(nome, default=None):
            return next((flags[i + 1] for i, a in enumerate(flags)
                         if a == nome and i + 1 < len(flags)), default)
        return filtros_servidor(arg, lambda f: f in flags)

    extra, erros = fs(["--ranking", "impressions", "--percentil", "50",
                       "--score", "winning,optimized", "--faixas", "55-64,65",
                       "--ativos", "--min-dias", "30", "--por-marca", "2",
                       "--colapsar"])
    assert erros == [], erros
    assert extra == {"ranking_method": "impressions", "percentile_floor": 50,
                     "performance_scores": "winning,optimized",
                     "age_audience": "55-64,65", "status": "active",
                     "run_time": 30, "ads_per_brand_limit": 2,
                     "collapse_variants": True}, extra

    extra, erros = fs(["--ranking", "custom", "--pesos", "60,30,10"])
    assert erros == [] and extra["custom_weights"] == {
        "impressions": 60, "run_time": 30, "duplication": 10}, (extra, erros)

    # combinações que a API rejeitaria — pega antes de gastar crédito
    casos = {
        "--ranking inválido": (["--ranking", "popularidade"], "inválido"),
        "percentil sem ranking": (["--percentil", "50"], "só funciona junto"),
        "percentil fora de 0-99": (["--ranking", "impressions", "--percentil", "120"], "0-99"),
        "pesos que não somam 100": (["--ranking", "custom", "--pesos", "50,30,10"], "somar 100"),
        "pesos sem ranking custom": (["--ranking", "impressions", "--pesos", "60,30,10"],
                                     "--ranking custom"),
        "score inexistente": (["--score", "otimo"], "--score"),
        "bucket de idade inventado": (["--faixas", "55-70"], "buckets"),
        "min-dias não numérico": (["--min-dias", "muitos"], "inteiro"),
    }
    for nome, (flags, esperado) in casos.items():
        _, erros = fs(flags)
        assert any(esperado in e for e in erros), f"{nome}: {erros}"

    # --- regressões do review adversarial (não devem voltar) ---
    # tipos vindos como string não podem derrubar o ranking
    assert inteiro("30") == 30 and inteiro(55.0) == 55 and inteiro(None) is None
    assert inteiro(True) is None and inteiro("abc", 0) == 0
    sujo = normaliza({"id": 1, "days_active": "30", "ad_spend_range_score": "2",
                      "age_audience_min": "55", "age_audience_max": "64",
                      "body": None, "brand": ["A", "B"]}, "BR")
    assert sujo["dias_ativo"] == 30 and sujo["spend_score"] == 2
    assert sujo["idade_min"] == 55 and sujo["copy"] == "" and sujo["marca"] == "A, B"
    assert ranqueia([sujo], (55, 70))[0]["cobertura_publico"] > 0  # não estoura

    # respostas malformadas degradam pra [] com log, sem matar a outra geo
    for forma in ({"result": None}, {"result": {"content": []}},
                  {"result": {"content": None}}, {"result": {"content": [{"text": None}]}},
                  {"result": {"content": [{"text": "{\"data\": {\"a\": 1}}"}]}},
                  {"result": {"content": [{"text": "[]"}]}}, "nem dict"):
        ads, _ = busca_geo("tok", "q", "BR", 5, post=lambda p, t, f=forma: f)
        assert ads == [], forma
    # data com item que não é dict é filtrado
    ads, _ = busca_geo("tok", "q", "BR", 5, post=lambda p, t: {"result": {"content": [
        {"text": json.dumps({"data": [cru, "lixo", None]})}]}})
    assert len(ads) == 1

    # "data: " dentro da copy não pode ser lido como SSE (era o 504 fantasma)
    class Resp:
        def __init__(self, corpo, tipo): self.corpo, self.headers = corpo, {"Content-Type": tipo}
        def read(self): return self.corpo.encode()
        def __enter__(self): return self
        def __exit__(self, *a): return False
    corpo_json = json.dumps({"result": {"content": [{"text": json.dumps(
        {"data": [dict(cru, body="veja data: isso")]})}]}})
    urlopen_real = urllib.request.urlopen
    urllib.request.urlopen = lambda req, timeout=None: Resp(corpo_json, "application/json")
    try:
        ads, _ = busca_geo("tok", "q", "BR", 5)
        assert len(ads) == 1, ads
        # e resposta ilegível não gasta 3 tentativas
        urllib.request.urlopen = lambda req, timeout=None: Resp("<html>", "application/json")
        t0 = time.monotonic()
        try:
            busca_geo("tok", "q", "BR", 5)
            raise AssertionError("deveria ter levantado")
        except RuntimeError as err:
            assert "ilegível" in str(err), err
            assert time.monotonic() - t0 < 1, "não deveria ter dormido entre retries"
    finally:
        urllib.request.urlopen = urlopen_real

    # path traversal via id remoto não escapa de refs/
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "refs"
        chamou = {"n": 0}
        def falso_urlopen(req, timeout=None):
            chamou["n"] += 1
            return Resp("", "image/jpeg")
        class RespBin(Resp):
            def read(self): return b"\xff\xd8\xffdados"
        urllib.request.urlopen = lambda req, timeout=None: RespBin("", "image/jpeg")
        try:
            refs = [{"id": "../../ESCAPOU", "imagem": "http://x/a.jpg"},
                    {"id": 42, "imagem": "http://x/b.jpg"}]
            baixa_imagens(refs, base)
            escritos = sorted(p.name for p in Path(tmp).rglob("*.jpg"))
            assert escritos == ["42.jpg", "ESCAPOU.jpg"], escritos
            assert all(p.parent == base for p in Path(tmp).rglob("*.jpg")), "escapou de refs/"
            # HTML no lugar de imagem não é gravado
            urllib.request.urlopen = lambda req, timeout=None: Resp("<html>nope</html>", "text/html")
            r2 = [{"id": 99, "imagem": "http://x/c.jpg"}]
            baixa_imagens(r2, base)
            assert not (base / "99.jpg").exists() and "arquivo" not in r2[0]
        finally:
            urllib.request.urlopen = urlopen_real

    # validação de CLI acontece ANTES de qualquer rede/crédito (main devolve 2)
    import contextlib, io
    def cli(*flags):
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            rc = main(list(flags))
        return rc, saida.getvalue()
    for flags, esperado in (
            (("--br", "q", "--filtro", "geo=US"), "não é permitido"),
            (("--br", "q", "--filtro", "ad_format=video"), "não é permitido"),
            (("--br", "q", "--filtro", "limit=99"), "não é permitido"),
            (("--br", "q", "--limit", "muitos"), "--limit precisa"),
            (("--br", "q", "--limit", "0"), "--limit precisa"),
            (("--br", "q", "--limit", "500"), "--limit precisa"),
            (("--br", "q", "--idade", "abacaxi"), "--idade"),
            (("--br", "q", "--idade", "70-55"), "menor"),
            (("--br", "q", "--pesos", "-60,150,10"), "entre 0 e 100"),
    ):
        rc, txt = cli(*flags)
        assert rc == 2 and esperado in txt, (flags, rc, txt)
    # espaço no CSV é limpo antes de ir pro servidor
    extra_csv, erros_csv = fs(["--faixas", "55-64, 65", "--score", "winning, growing"])
    assert erros_csv == [] and extra_csv["age_audience"] == "55-64,65" \
        and extra_csv["performance_scores"] == "winning,growing", extra_csv

    # extra chega intacto na chamada
    visto = {}
    def espia(payload, token):
        visto.update(payload["params"]["arguments"])
        return resposta([cru])
    busca_geo("tok", "q", "BR", 5, post=espia,
              extra={"ranking_method": "impressions", "percentile_floor": 50})
    assert visto["ranking_method"] == "impressions" and visto["percentile_floor"] == 50
    assert visto["ad_format"] == "image" and visto["geo"] == "BR", visto

    # P2-3: 4xx de cliente (exceto 408/429) falha NA HORA com causa nomeada —
    # não gasta 4 retries nem se disfarça de "504 persistente". 5xx/408/429/
    # timeout continuam com retry.
    for code, trecho in ((401, "token"), (403, "permiss"), (400, "inválid")):
        n = {"c": 0}
        def post_4xx(payload, token, c=code, st=n):
            st["c"] += 1
            raise urllib.error.HTTPError("u", c, "err", {}, None)
        t0 = time.monotonic()
        try:
            chamar({"jsonrpc": "2.0", "id": 1, "method": "tools/call"},
                   "tok", tentativas=4, espera=0.01, post=post_4xx)
            raise AssertionError(f"HTTP {code} deveria ter levantado")
        except RuntimeError as err:
            msg = str(err).lower()
            assert n["c"] == 1, f"HTTP {code} retried {n['c']}x: {err}"
            assert trecho in msg or str(code) in msg, (code, err)
            assert time.monotonic() - t0 < 0.5, f"HTTP {code} dormiu em retry"
    # transitórios: 500/504/429 e timeout esgotam tentativas
    for label, factory in (
            ("500", lambda: urllib.error.HTTPError("u", 500, "err", {}, None)),
            ("504", lambda: urllib.error.HTTPError("u", 504, "err", {}, None)),
            ("429", lambda: urllib.error.HTTPError("u", 429, "err", {}, None)),
            ("timeout", lambda: TimeoutError("timed out")),
    ):
        n = {"c": 0}
        def post_tr(payload, token, f=factory, st=n):
            st["c"] += 1
            raise f()
        try:
            chamar({"jsonrpc": "2.0", "id": 1, "method": "tools/call"},
                   "tok", tentativas=3, espera=0, post=post_tr)
            raise AssertionError(f"{label} deveria esgotar retries")
        except RuntimeError as err:
            assert n["c"] == 3, f"{label}: tentativas={n['c']}, err={err}"
            assert "não respondeu" in str(err), err

    # P2-6: depois de gastar crédito, falha ao gravar --out tem que logar
    # estruturado e devolver exit != 0 — traceback cru não comunica.
    # Sem secret/PII no log (nada de token).
    import tempfile as _tf
    with _tf.TemporaryDirectory() as tmp:
        # arquivo no lugar do diretório pai: mkdir no path estoura OSError
        bloqueado = Path(tmp) / "nao-e-dir"
        bloqueado.write_text("sou arquivo", encoding="utf-8")
        destino_ruim = bloqueado / "banco-referencias.json"
        buf_err = io.StringIO()
        with contextlib.redirect_stderr(buf_err), contextlib.redirect_stdout(io.StringIO()):
            rc = _grava_banco(
                {"alvo_idade": None, "creditos_restantes": 1, "refs": [{"id": 1}]},
                destino_ruim)
        assert rc != 0, rc
        err_txt = buf_err.getvalue()
        assert err_txt.strip(), "OSError na gravação sem log estruturado"
        eventos = [json.loads(ln) for ln in err_txt.splitlines() if ln.strip()]
        assert any(e.get("svc") == SVC and e.get("err") for e in eventos), eventos
        blob = json.dumps(eventos, ensure_ascii=False)
        assert "gh_" not in blob and "Bearer" not in blob
        assert "token" not in blob.lower()

    print("selfcheck OK")
    return 0


if __name__ == "__main__":
    import urllib.error  # usado no selfcheck
    sys.exit(main(sys.argv[1:]))
