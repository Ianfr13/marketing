#!/usr/bin/env python3
"""PreToolUse: bloqueia geração de imagem enquanto os briefs da leva têm erro.

Casa em `mcp__wavespeed__*`. Só age quando o alvo está em `briefing/ads` — em
qualquer outro projeto/pasta sai calado (exit 0). Se os briefs não passam no
ads_validate.py, sai 2: o Claude Code bloqueia a chamada e devolve o stderr
pro modelo, que aí corrige em vez de gerar imagem errada.

ponytail: fail-open em erro interno do hook — é um gate de qualidade de copy,
não de segurança. Travar a geração por bug do hook seria pior que o furo.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

SVC = "offer-copy/ads_gate"
# Caminho até `briefing/ads`. Antes era `\S*`, que truncava em espaço
# ("/Users/Jane Doe/.../briefing/ads" virava "Doe/.../briefing/ads") e o
# gate validava pasta errada — falso-bloqueio. Agora:
#   - absoluto (/, \, C:\): segmentos podem ter espaço (Jane Doe)
#   - relativo: segmentos SEM espaço (evita engolir "salve em ..." antes)
# Match NÃO começa no meio de frase solta: absoluto exige root/drive;
# relativo ancora em início/whitespace. Assim "salve em /x/briefing/ads/..."
# captura só `/x/briefing/ads`, sem despejar a frase no log.
ALVO = re.compile(
    r"("
    r"(?:[A-Za-z]:)?[/\\](?:[^/\\\n]+[/\\])*briefing[/\\]ads"
    r"|(?:^|(?<=[\s\"'=]))(?:(?:[^/\\\s\n]+[/\\])+)?briefing[/\\]ads"
    r")"
    r"(?=[/\\]|$)"
)
# Marcadores do schema do brief offer-copy. UM termo solto (ex. text_on_image
# num prompt de outro projeto) NÃO basta — senão o gate bloqueia mcp__wavespeed
# alheio, contradizendo o "em qualquer outro projeto/pasta sai calado".
# Exige ≥2 marcadores distintos: combinação que só o schema nosso produz.
# keep_from_previous_ad fica (legado) pra não reabrir o furo de omissão de destino.
MARCADORES_SCHEMA = (
    "reference_analysis",
    "text_on_image",
    "keep_from_reference",
    "change_from_reference",
    "creative_format",
    "keep_from_previous_ad",
)
ASSINATURA_MIN = 2


def log(msg, **extra):
    print(json.dumps({"svc": SVC, "msg": msg, **extra}), file=sys.stderr)


def textos(valor, profundidade=0):
    """Todas as strings do input da tool, sem estourar recursão."""
    if profundidade > 12:
        return
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, dict):
        for v in valor.values():
            yield from textos(v, profundidade + 1)
    elif isinstance(valor, (list, tuple)):
        for v in valor:
            yield from textos(v, profundidade + 1)


def eh_schema_nosso(valor):
    """True só se o input carrega a combinação do schema offer-copy (≥2 marcadores)."""
    blob = " ".join(textos(valor))
    achados = {m for m in MARCADORES_SCHEMA if m in blob}
    return len(achados) >= ASSINATURA_MIN


def acha_ads_dir(valor):
    """Primeiro caminho `.../briefing/ads` dentro do input da tool."""
    for texto in textos(valor):
        m = ALVO.search(texto)
        if m:
            return m.group(1)
    return None


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception as err:
        log("payload ilegível — liberando", err=str(err))
        return 0
    if not isinstance(payload, dict):
        log("payload não é objeto — liberando", tipo=type(payload).__name__)
        return 0

    tool_input = payload.get("tool_input") or {}
    ads_dir = acha_ads_dir(tool_input)
    if not ads_dir:
        # sem caminho no input: se o prompt tem a assinatura do nosso schema, é
        # criativo de oferta e o modelo omitiu o destino — exigir explícito, em
        # vez de deixar passar (era o furo: gate virava no-op sem output_directory)
        if eh_schema_nosso(tool_input):
            log("geração bloqueada: destino não declarado",
                tool=payload.get("tool_name", "?"))
            print(
                "GERAÇÃO BLOQUEADA pelo gate do offer-copy: esta chamada é de "
                "criativo de oferta (o prompt usa o schema do brief) mas não "
                "declara o destino. Passe `output_directory` apontando pra "
                "`.offer/<oferta>/briefing/ads/gen` — o gate precisa saber qual "
                "leva validar antes de gerar.", file=sys.stderr)
            return 2
        return 0  # não é geração de criativo de oferta; não é da nossa conta

    ads_dir = Path(ads_dir)
    if not ads_dir.is_dir():
        if ads_dir.parent.is_dir():
            ads_dir = ads_dir.parent
        elif not eh_schema_nosso(tool_input):
            # caminho fantasma em texto livre ("salve em /x/briefing/ads/...")
            # — não é leva nossa. Sair calado; o path extraído já é só o
            # trecho plausível (não a frase), mas nem precisa logar.
            return 0
        # criativo nosso com destino que não existe: deixa o validador falar
    validador = Path(__file__).resolve().parent.parent / "scripts" / "ads_validate.py"
    if not validador.is_file():
        log("validador ausente — liberando", path=str(validador))
        return 0

    try:
        r = subprocess.run([sys.executable, str(validador), str(ads_dir)],
                           capture_output=True, text=True, timeout=60)
    except Exception as err:
        log("validador não rodou — liberando", err=str(err), ads_dir=str(ads_dir))
        return 0

    if r.returncode == 0:
        return 0

    log("geração bloqueada: briefs com erro",
        tool=payload.get("tool_name", "?"), ads_dir=str(ads_dir),
        rc=r.returncode)
    print(
        # a mensagem não nomeia `anuncio-*.md`: com a rota B (plano-criativos) o
        # erro mora em outro arquivo, e mandar corrigir o arquivo errado faz o
        # modelo editar no vazio até desistir e contornar o gate
        "GERAÇÃO BLOQUEADA pelo gate do offer-copy: esta leva não passa no "
        f"ads_validate.py. Corrija TODOS os ERROs abaixo em {ads_dir} (cada "
        "ERRO nomeia o arquivo) e tente gerar de novo. Não contorne o gate, "
        "não gere por outro caminho.\n\n" + (r.stdout or "") + (r.stderr or ""),
        file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
