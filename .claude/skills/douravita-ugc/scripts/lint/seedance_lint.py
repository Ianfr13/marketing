#!/usr/bin/env python3
"""
seedance_lint.py — Pre-flight linter for UGC talking-head clip prompts
======================================================================

Linter de pré-submissão para prompts Wavespeed Seedance 2.0 i2v usados no
pipeline `douravita-ugc`. Roda antes de toda chamada `wavespeed.submit_clip`
para capturar erros prevíveis em construction-time (não depois do credit
burn de ~$3/clip).

Adaptado de OSideMedia/higgsfield-ai-prompt-skill v3.7.9 (`seedance_lint.py`,
MIT). Reescrito enxuto para nosso contexto: 1 personagem 55+, PT-BR
inline, Reference-Based prompt mode, talking-head review review.

O QUE CHECA
-----------

FAIL (não submeter — credit burn provável):
  - Word count > 220 (text encoder hard-fail)
  - Word count < 30 (cena sem informação suficiente)
  - Diálogo PT-BR ausente — sem padrão `She speaks in Portuguese/Brazilian
    Portuguese ... : "..."`
  - Idade explícita no texto (`55-year-old`, `senior`, `elderly`,
    `young`, `mid-50s`) — Seedance é age-blind
  - Câmera ambígua / faltando — sem termo nomeado do camera-playbook
  - Múltiplos movimentos de câmera empilhados (handheld + push-in + pan)
  - Música / narrador off-screen / caption pedidos no positivo

WARN (provável passar, mas pode melhorar):
  - Anti-slop words (`epic`, `cinematic`, `dynamic`, `dramatic`,
    `stunning`, `beautiful`, `mesmerizing`)
  - Diálogo PT-BR > 25 palavras (lip-sync degrada > 10s de fala)
  - Diálogo PT-BR < 5 palavras (clip vazio?)
  - Word count > 180 (entrando em risk territory)
  - Sem closing block (`No background music, no narration voiceover,
    no on-screen captions`)
  - Falta de declaração de idioma/sotaque antes da aspa do diálogo
  - Pontuação CAPS dentro do diálogo (não cria ênfase no Seedance)
  - Sotaque PT-PT detectado (`European Portuguese`, `Portugal accent`)

INFO (suggestion):
  - Conflitos de movimento (`handheld` + `tripod static`)
  - Anatomia detalhada que pode tropeçar NSFW (`bare shoulders`,
    `tight-fitting`)
  - Ausência de ambient audio declarado

USO
---

  python3 seedance_lint.py "<prompt text>"
  echo "<prompt text>" | python3 seedance_lint.py
  python3 seedance_lint.py --file prompt.txt
  python3 seedance_lint.py --json "<prompt>"        # output JSON estruturado
  python3 seedance_lint.py --strict "<prompt>"      # WARN também sai != 0

Exit codes: 0 = PASS or WARN only, 1 = any FAIL (or any WARN if --strict).

INTEGRAÇÃO
----------

Integrar em `scripts/steps/06_clips.py` antes da chamada Wavespeed:

    from lint.seedance_lint import lint, verdict_of
    findings = lint(prompt_text)
    v = verdict_of(findings)
    if v == "FAIL":
        raise ClipPromptInvalid(render_report(prompt_text, findings))
    if v == "WARN":
        logger.warning("Seedance preflight WARN: %s", ...)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, asdict
from typing import Iterable


# ── Regex patterns ─────────────────────────────────────────────────────

# Idade explícita — Seedance é age-blind. Idade aparece no board, não no texto.
AGE_MARKERS = [
    r"\b\d{1,3}[- ]?year[- ]?old\b",
    r"\b(in her|in his|her|his) (early|mid|late) (\d{2}s?)\b",
    r"\b(mid|early|late)[- ]?\d{2}s?\b",
    r"\bsenior(s)?\b",
    r"\belder(ly|s)?\b",
    r"\baging\b",
    r"\bmiddle[- ]aged\b",
    r"\bmenopausal\b",
    r"\bold(er)? (man|woman|lady|gentleman)\b",
    r"\byoung(er)? (man|woman|lady|gentleman)\b",
    r"\bteen(ager|aged)?\b",
    r"\bchild(ren)?\b",
    r"\bkid(s)?\b",
    r"\bboy(s)?\b",
    r"\bgirl(s)?\b",
]

# Anti-slop — marketing register correlated com flags + zero info.
ANTI_SLOP = [
    r"\bbeautiful(ly)?\b",
    r"\bstunning(ly)?\b",
    r"\bepic\b",
    r"\bmesmerizing(ly)?\b",
    r"\bawe[- ]inspiring\b",
    r"\bmasterfully\b",
    r"\bmeticulously\b",
    r"\bexquisitely\b",
    r"\bbreathtaking(ly)?\b",
    r"\bcinematic masterpiece\b",
    r"\bultra[- ]realistic\b",
    r"\bvisual feast\b",
    r"\bseamlessly\b",
    r"\beffortlessly\b",
    r"\bflawlessly\b",
    r"\bmind[- ]blowing\b",
    r"\bjaw[- ]dropping\b",
    r"\bcinematic\b",   # bare adjective; nomear lente/grade em vez
    r"\bdynamic\b",
    r"\bdramatic(ally)?\b",
    r"\bemotional\b",
]

# Camera vocabulary (de camera-playbook.md). Pelo menos UM deve aparecer.
CAMERA_VOCAB = [
    r"\blocked[- ]off\b",
    r"\bstatic\b",
    r"\bhandheld\b",
    r"\bbreathing wobble\b",
    r"\bpush[- ]in\b",
    r"\bpull[- ]back\b",
    r"\btripod\b",
    r"\bselfie\b",
    r"\bsway\b",
    r"\bmacro\b",
    r"\bcamera motion\b",
    r"\bcamera (movement|stays|holds|sits|sits at)\b",
    r"\bcamera (slowly|gently|softly) (push|pull|drift)\b",
    r"\bzero (camera )?movement\b",
    r"\bno (camera )?movement\b",
    r"\bframe(d| holds| stays)\b",
]

# Multi-motion detection — combinar 2+ destes num clip = motion stack.
MOTION_VERBS = [
    "push-in", "push in", "pull-back", "pull back", "dolly", "tracking",
    "pan", "tilt", "crane", "zoom", "orbit", "whip", "drift", "rise",
]

# Closing block keywords. Idealmente todos presentes.
CLOSING_KEYS = [
    r"no background music",
    r"no narration",
    r"no (on[- ]screen )?captions?",
    r"no text overlay",
    r"no off[- ]screen narrator",
    r"solo subject",
]

# Pedidos contraditórios — pedir música/narrator no positivo destrói tom UGC.
# Detect "X" without immediately-preceding "no " or "without ".
POSITIVE_BAD_REQUESTS = [
    r"(?<!no )(?<!without )(?<!zero )\bbackground music\b",
    r"(?<!no )(?<!without )\b(soft|gentle|warm) (piano|guitar|music)\b",
    r"(?<!no )(?<!without )\bvoiceover narration\b",
    r"(?<!no )(?<!without )\boff[- ]screen narrator\b",
    r"(?<!no )(?<!without )\bon[- ]screen captions?\b",
    r"(?<!no )(?<!without )\btext overlay\b",
    r"(?<!no )(?<!without )\bnarration voiceover\b",
]

# Anatomia que tropeça NSFW. INFO-level — depende do contexto.
NSFW_RISK_ANATOMY = [
    r"\bbare\b",
    r"\bcleavage\b",
    r"\btight[- ]fitting\b",
    r"\brevealing\b",
    r"\bcurvy\b",
    r"\bsensual\b",
    r"\bseductive\b",
    r"\bsultry\b",
    r"\bprovocative\b",
]

# PT-PT giveaways
PT_PT_MARKERS = [
    r"\bEuropean Portuguese\b",
    r"\bPortugal accent\b",
    r"\bLisbon accent\b",
    r"\bPortuguese from Portugal\b",
]

# PT-PT negation context — when "European Portuguese" appears preceded by
# "NOT " (uppercase), it's a guardrail (anti-PT-PT), not an infraction.
PT_PT_NEGATION_PREFIXES = ("not ", "no ", "never ", "without ", "avoid ", "avoiding ")

# Cadenced template markers
CADENCED_HARD_CUT = re.compile(r"Hard cut to\.", re.IGNORECASE)
# v3 (2026-05-19): cadenced agora tem só 2 cuts (Cut 1 + Cut 2).
CADENCED_CUT_LABEL = re.compile(r"\bCut\s*([12])\b", re.IGNORECASE)
CADENCED_TRIPOD_LABEL = re.compile(
    r"Cut\s*[123][^\n]*\bTRIPOD\b[^\n]*", re.IGNORECASE
)
# Within a TRIPOD cut, these tokens indicate motion that bled in from SELFIE POV.
TRIPOD_FORBIDDEN_MOTION = [
    r"\bhandheld\b",
    r"\bshake\b",
    r"\bmicro[- ]shake\b",
    r"\bsway\b",
    r"\bbreathing wobble\b",
    r"\bdrift\b",
]

# Dialogue extraction — match either Portuguese phrasing variant.
# Suporta "Brazilian Portuguese", "Brazilian Portuguese (pt-BR)", "Portuguese", "pt-BR" como anchors.
DIALOG_PATTERNS = [
    re.compile(
        r"she speaks in (?:clear\s+)?(brazilian portuguese(?:\s*\(pt-?br\))?|portuguese(?:\s*\(pt-?br\))?|pt-?br)"
        r"[^\"]*[:\-]\s*\"([^\"]+)\"",
        re.IGNORECASE,
    ),
    re.compile(
        r"in (?:clear\s+)?(brazilian portuguese(?:\s*\(pt-?br\))?|portuguese(?:\s*\(pt-?br\))?|pt-?br)"
        r"[^\"]*[:\-]\s*\"([^\"]+)\"",
        re.IGNORECASE,
    ),
    # Fallback — qualquer aspa dupla com fala
    re.compile(r"\"([^\"]{5,})\""),
]


# ── Data ───────────────────────────────────────────────────────────────


@dataclass
class Finding:
    severity: str  # FAIL | WARN | INFO
    rule: str
    hit: str
    fix: str

    def to_dict(self) -> dict:
        return asdict(self)


# ── Helpers ────────────────────────────────────────────────────────────


def _matches(patterns: Iterable[str], text: str) -> list[str]:
    hits: list[str] = []
    for pat in patterns:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            hits.append(m.group(0))
    return hits


def _word_count(text: str) -> int:
    return len(re.findall(r"\b\w+\b", text))


# Negation tokens — when one of these immediately precedes a motion verb,
# the verb is being explicitly forbidden (UGC closing block style) and
# must NOT count as a motion hit.
_NEGATION_TOKENS = ("no ", "without ", "n't ", "sem ", "nenhum ", "nenhuma ", "zero ")


def _is_negated(text: str, match_start: int) -> bool:
    """Return True if the motion verb match at `match_start` is preceded by a negation token."""
    window = text[max(0, match_start - 12):match_start].lower()
    return any(window.endswith(tok) for tok in _NEGATION_TOKENS)


def _count_motion_hits(text: str) -> list[str]:
    """Return list of motion verbs present in `text`, EXCLUDING negated occurrences.

    >>> _count_motion_hits("no panning, no zoom, no drift")
    []
    >>> sorted(_count_motion_hits("pan and zoom while drift"))
    ['drift', 'pan', 'zoom']
    """
    hits: list[str] = []
    for v in MOTION_VERBS:
        for m in re.finditer(rf"\b{re.escape(v)}\b", text, flags=re.IGNORECASE):
            if not _is_negated(text, m.start()):
                hits.append(v)
                break  # one hit per verb is enough
    return hits


def _extract_dialog(text: str) -> str | None:
    for pat in DIALOG_PATTERNS[:2]:  # priorizar padrões com lang declarada
        m = pat.search(text)
        if m:
            return m.group(2)
    # Fallback — qualquer aspa dupla longa
    m = DIALOG_PATTERNS[2].search(text)
    if m:
        return m.group(1)
    return None


def _dialog_has_lang_declaration(text: str) -> bool:
    # Padrão estruturado "speaks in <lang> ... : <quote>"
    if any(p.search(text) for p in DIALOG_PATTERNS[:2]):
        return True
    # Padrão cadenced: âncora PT-BR + diálogo + cuts. Aceita declaração
    # solta de "Brazilian Portuguese (pt-BR)" mesmo se o regex estruturado
    # não casar exatamente (ex.: separadores extras, vírgulas no meio).
    if re.search(r"Brazilian Portuguese\s*\(pt-?br\)", text, re.IGNORECASE):
        return True
    return False


def _is_cadenced(text: str) -> bool:
    """Detect continuous v3.1 template (1 take, no hard cut, transition phrase).

    v3.1 removeu hard cuts internos — agora o pipeline NUNCA deve emitir
    "Hard cut to." em prompt de clip. Detectamos o template novo pela
    presença da frase âncora "Single continuous take" OU pelas seções
    "Starting pose" + "Ending pose" (ambas obrigatórias no template).
    """
    if re.search(r"\bsingle continuous take\b", text, flags=re.IGNORECASE):
        return True
    if re.search(r"\bstarting pose\b", text, flags=re.IGNORECASE) and \
       re.search(r"\bending pose\b", text, flags=re.IGNORECASE):
        return True
    return False


def _pt_pt_real_hits(text: str) -> list[str]:
    """Return PT-PT marker hits that are NOT preceded by a negation token.

    'NOT European Portuguese' is a guardrail, not an infraction.
    """
    hits: list[str] = []
    for pat in PT_PT_MARKERS:
        for m in re.finditer(pat, text, flags=re.IGNORECASE):
            window = text[max(0, m.start() - 12):m.start()].lower()
            if any(window.endswith(tok) for tok in PT_PT_NEGATION_PREFIXES):
                continue
            hits.append(m.group(0))
    return hits


def _cadenced_hard_cut_positions(text: str) -> list[int]:
    return [m.start() for m in CADENCED_HARD_CUT.finditer(text)]


def _cadenced_tripod_motion_leaks(text: str) -> list[str]:
    """For each TRIPOD-labeled cut, flag forbidden motion tokens within it."""
    leaks: list[str] = []
    # Find each Cut N ... block, until the next "Cut N" or "Hard cut to." or end.
    cut_starts = list(CADENCED_CUT_LABEL.finditer(text))
    for i, m in enumerate(cut_starts):
        start = m.start()
        end = cut_starts[i + 1].start() if i + 1 < len(cut_starts) else len(text)
        block = text[start:end]
        if not re.search(r"\bTRIPOD\b", block, flags=re.IGNORECASE):
            continue
        # Look for forbidden motion outside of negated contexts inside this block.
        for pat in TRIPOD_FORBIDDEN_MOTION:
            for hit in re.finditer(pat, block, flags=re.IGNORECASE):
                # Skip if negated within this block ("no shake", "no breathing wobble").
                window = block[max(0, hit.start() - 12):hit.start()].lower()
                if any(window.endswith(tok) for tok in _NEGATION_TOKENS):
                    continue
                leaks.append(hit.group(0))
    return leaks


# ── Main lint ──────────────────────────────────────────────────────────


def lint(prompt: str) -> list[Finding]:
    findings: list[Finding] = []
    text = prompt.strip()

    if not text:
        findings.append(Finding("FAIL", "empty", "", "Prompt is empty."))
        return findings

    wc = _word_count(text)
    cadenced = _is_cadenced(text)

    # ── FAIL rules ────────────────────────────────────────────────────

    # Overlength — contextual.
    # Continuous v3.3 prompts (anchor + transition + 2 poses + audio_opening
    # + audio_closing + closing block) naturalmente rodam em 450-560 words.
    # Limite Seedance text encoder real é ~600 antes de truncar.
    overlength_limit = 600 if cadenced else 220
    if wc > overlength_limit:
        findings.append(Finding(
            "FAIL", "overlength", f"{wc} words (limit {overlength_limit})",
            f"Over {overlength_limit} words hard-fails the Seedance text encoder. "
            f"{'Cadenced v3 template caps at 380 (2 cuts + anchor + closing) — trim cut descriptors.' if cadenced else 'Cut to 80-180 words. Keep Identity Block + Motion Block + dialogue; trim everything else.'}"
        ))

    if wc < 30:
        findings.append(Finding(
            "FAIL", "too-short", f"{wc} words",
            "Under 30 words — the model has no scene to interpret. Add "
            "identity anchor, camera motion, ambient audio, and the "
            "dialogue line."
        ))

    hits = _matches(AGE_MARKERS, text)
    if hits:
        findings.append(Finding(
            "FAIL", "age-marker", ", ".join(sorted(set(hits))),
            "Seedance is age-blind — age in text causes identity drift. "
            "Describe by role/clothing/posture instead "
            "('the same woman from the input image', 'grey-streaked hair'). "
            "Age comes from the board image, not the prompt."
        ))

    dialog = _extract_dialog(text)
    if dialog is None:
        findings.append(Finding(
            "FAIL", "no-dialog", "",
            "No PT-BR dialogue detected. Talking-head UGC requires inline "
            "dialogue in the format: She speaks in Brazilian Portuguese "
            "with a warm natural accent: \"...\"."
        ))

    # Multi-motion overload
    # Negated occurrences ("no panning", "without zoom", "sem drift", "nenhum tilt")
    # do NOT count — UGC closing blocks legitimately negate camera motions.
    #
    # Em cadenced é esperado ter motion verbs distintos entre cuts diferentes
    # (cut 1 SELFIE = sway, cut 2 TRIPOD = static, cut 3 SELFIE = sway). O
    # motion-stack só faz sentido DENTRO de um cut — pula a regra em cadenced
    # e delega pra `cadenced-mixed-motion` que opera por bloco.
    #
    # Examples:
    #   "no panning, no zoom, no drift"  -> 0 hits  (all negated)
    #   "panning and zoom while drift"   -> 3 hits  (none negated)
    if not cadenced:
        motion_hits = _count_motion_hits(text)
        if len(motion_hits) >= 2:
            findings.append(Finding(
                "FAIL", "motion-stack",
                ", ".join(motion_hits),
                "Multi-motion camera overload — stacking 2+ camera motions in "
                "one clip produces unreadable output. Pick ONE: STATIC, "
                "SUBTLE_SWAY, SLOW_PUSH, or MACRO_CUT. See camera-playbook.md."
            ))

    # Positive requests for things that destroy UGC tone
    bad_pos = _matches(POSITIVE_BAD_REQUESTS, text)
    if bad_pos:
        findings.append(Finding(
            "FAIL", "positive-bad-request", ", ".join(sorted(set(bad_pos))),
            "Background music / narration / on-screen captions / text "
            "overlay must be NEGATED, not requested. UGC tone is broken "
            "by music or off-screen voice. Use the canonical closing "
            "block: 'No background music, no narration voiceover, "
            "no on-screen captions, no text overlay.'"
        ))

    # Camera vocab missing
    if not _matches(CAMERA_VOCAB, text):
        findings.append(Finding(
            "FAIL", "no-camera", "",
            "No camera vocabulary detected. Name the motion literally "
            "from camera-playbook.md: 'locked-off on tripod, static', "
            "'subtle handheld sway, breathing wobble only', "
            "'slow gentle push-in over the clip duration'."
        ))

    # ── Cadenced-specific rules ───────────────────────────────────────

    if cadenced:
        hard_cut_positions = _cadenced_hard_cut_positions(text)

        # continuous-forbids-hard-cut (v3.1, 2026-05-19): clips agora são 1 take
        # contínuo sem hard cut interno. Smoke 2026-05-19 mostrou que hard cuts
        # a cada 4s picotavam a naturalidade da fala. Bloqueia qualquer ocorrência.
        if hard_cut_positions:
            findings.append(Finding(
                "FAIL", "continuous-forbids-hard-cut",
                f"{len(hard_cut_positions)} 'Hard cut to.' marker(s)",
                "Template continuous v3.1 NÃO usa hard cuts internos. Remover "
                "todas as ocorrências de 'Hard cut to.' do prompt. Em vez disso, "
                "descrever a transição como natural (câmera ou corpo se move "
                "suavemente do starting pose para o ending pose ~mid-clip)."
            ))

        # continuous-missing-transition (v3.1): o prompt deve descrever a transição
        # suave entre starting pose e ending pose. Sem isso o Seedance fica "preso"
        # numa pose só.
        if not re.search(r"\b(natural transition|transition|transitions)\b", text, flags=re.IGNORECASE):
            findings.append(Finding(
                "WARN", "continuous-missing-transition",
                "no transition phrase",
                "Template continuous v3.1 espera frase descrevendo a transição "
                "suave entre starting pose e ending pose (ex: 'Natural transition "
                "(around 4s): the framing shifts SMOOTHLY...'). Sem isso o Seedance "
                "pode manter a mesma pose durante o clip inteiro."
            ))

        # cadenced-mixed-motion: cut TRIPOD com tokens de motion handheld.
        leaks = _cadenced_tripod_motion_leaks(text)
        if leaks:
            findings.append(Finding(
                "FAIL", "cadenced-mixed-motion",
                ", ".join(sorted(set(leaks))),
                "TRIPOD cut contains handheld/shake/sway tokens — POV motion "
                "leak. In TRIPOD cuts use the canonical motion string from "
                "camera-table.yaml: 'locked-off on tripod, camera position "
                "fully static (no pan, no zoom, no shake, no drift), but the "
                "subject and her hands continue to move naturally inside the "
                "frame...'. See camera-playbook.md §Erro 3."
            ))

    # ── WARN rules ────────────────────────────────────────────────────

    # 'long' WARN — contextual. Cadenced naturally lives at 300-450; só faz
    # sentido alertar entre 380-450 ali. Em legacy, alerta entre 180-220.
    if cadenced:
        if 420 < wc <= overlength_limit:
            findings.append(Finding(
                "WARN", "long", f"{wc} words (cadenced)",
                "Cadenced prompt over 420 words is approaching the 450 cap. "
                "Trim cut descriptors before generating."
            ))
    else:
        if 180 < wc <= overlength_limit:
            findings.append(Finding(
                "WARN", "long", f"{wc} words",
                "Over 180 words is risk territory for the text encoder. "
                "Trim the least essential details before generating."
            ))

    hits = _matches(ANTI_SLOP, text)
    if hits:
        findings.append(Finding(
            "WARN", "anti-slop", ", ".join(sorted(set(hits))),
            "Marketing-register adjectives correlate with filter flags "
            "and waste tokens. Replace with named physical mechanisms "
            "('warm window light from screen-left', 'breathing wobble', "
            "'voice drops on the last word'). See seedance-prompt-craft.md "
            "§ Anti-Slop Vocabulary."
        ))

    if dialog is not None:
        dwc = _word_count(dialog)
        if dwc > 25:
            findings.append(Finding(
                "WARN", "dialog-too-long", f"{dwc} words",
                "Dialogue over 25 words exceeds ~10s of PT-BR speech at "
                "2.3 words/sec — lip-sync degrades. Split into two clips "
                "or compress."
            ))
        if dwc < 5 and dwc > 0:
            findings.append(Finding(
                "WARN", "dialog-too-short", f"{dwc} words",
                "Dialogue under 5 words may not justify a full clip. "
                "Consider whether the beat needs more substance or whether "
                "the segment should merge with adjacent clip."
            ))
        if re.search(r"[A-Z]{3,}", dialog):
            findings.append(Finding(
                "WARN", "dialog-caps",
                re.search(r"[A-Z]{3,}", dialog).group(0),
                "CAPS inside dialogue do not create emphasis in Seedance "
                "and can break lip-sync. Emphasis comes from position "
                "(end of sentence / after a pause) and punctuation."
            ))

    if dialog is not None and not _dialog_has_lang_declaration(text):
        findings.append(Finding(
            "WARN", "no-lang-declaration", "",
            "Dialogue present but no language/accent declaration before "
            "the quote. Without it Seedance may render PT-PT or generic. "
            "Use: 'She speaks in Brazilian Portuguese with a warm natural "
            "accent: \"...\"'."
        ))

    if not _matches(CLOSING_KEYS, text):
        findings.append(Finding(
            "WARN", "no-closing-block", "",
            "Closing block missing. UGC tone breaks without explicit "
            "negation. Append: 'No background music, no narration "
            "voiceover, no on-screen captions, no text overlay. Solo "
            "subject, no off-screen narrator.'"
        ))

    # PT-PT detection — ignora ocorrências negadas ('NOT European Portuguese'
    # é guardrail intencional do template cadenced).
    hits = _pt_pt_real_hits(text)
    if hits:
        findings.append(Finding(
            "WARN", "pt-pt-accent", ", ".join(sorted(set(hits))),
            "European Portuguese marker detected (non-negated context). "
            "Target is Brazilian. Use 'Brazilian Portuguese with a warm "
            "natural accent', or negate explicitly with 'NOT European "
            "Portuguese' as a guardrail."
        ))

    # ── INFO rules ────────────────────────────────────────────────────

    hits = _matches(NSFW_RISK_ANATOMY, text)
    if hits:
        findings.append(Finding(
            "INFO", "nsfw-risk-anatomy", ", ".join(sorted(set(hits))),
            "Sensual-register / revealing-anatomy tokens can trip "
            "Seedance NSFW classifier even on benign content. Consider "
            "neutral substitutions ('bare' → drop or generalize, "
            "'tight-fitting' → 'fitted'). See nsfw-handling.md."
        ))

    if "ambient audio" not in text.lower() and "ambient sound" not in text.lower() and "room tone" not in text.lower():
        findings.append(Finding(
            "INFO", "no-ambient-audio", "",
            "No ambient audio declared. Even silent room tone adds "
            "realism. Add: 'Ambient audio: soft kitchen ambience, faint "
            "refrigerator hum' or 'Ambient audio: room tone only, no "
            "other sounds'."
        ))

    return findings


def verdict_of(findings: list[Finding]) -> str:
    if any(f.severity == "FAIL" for f in findings):
        return "FAIL"
    if any(f.severity == "WARN" for f in findings):
        return "WARN"
    return "PASS"


# ── Rendering ──────────────────────────────────────────────────────────


def render_report(prompt: str, findings: list[Finding]) -> str:
    v = verdict_of(findings)
    wc = _word_count(prompt.strip())
    dialog = _extract_dialog(prompt)
    dwc = _word_count(dialog) if dialog else 0

    lines = []
    lines.append(f"Seedance UGC Preflight — {v}")
    lines.append("=" * 50)
    lines.append(f"  prompt words: {wc}")
    lines.append(f"  dialogue words: {dwc}")
    lines.append("")

    if not findings:
        lines.append("  No issues detected. Safe to submit to Wavespeed.")
        return "\n".join(lines)

    glyph = {"FAIL": "x", "WARN": "!", "INFO": "."}
    for f in findings:
        head = f"  [{glyph[f.severity]}] [{f.severity}] {f.rule}"
        if f.hit:
            head += f" — {f.hit}"
        lines.append(head)
        lines.append(f"      fix: {f.fix}")
        lines.append("")

    if v == "FAIL":
        lines.append("  Do NOT submit. Apply fixes above, re-run linter.")
    elif v == "WARN":
        lines.append("  Likely to render, but harden the weak spots first.")

    return "\n".join(lines)


# ── CLI ────────────────────────────────────────────────────────────────


_CADENCED_EXAMPLE = """A 9:16 vertical UGC clip continuing from the input image. The same woman from IMAGE1, same kitchen, same lighting, face visible throughout. Solo subject. Phone-camera grain. Identity and wardrobe locked across all frames — no morphing, no drift.

She speaks in clear Brazilian Portuguese (pt-BR) with a natural São Paulo accent, articulating each word distinctly at a calm conversational pace, NOT European Portuguese: "Minha filha — eu preciso te contar uma coisa. Mudou minha vida depois dos 65. E uma amiga me falou disso aqui."

Camera cadence — 3 cortes com hard cut interno:

Cut 1 (0-5.0s) — TIGHT_CLOSE_UP SELFIE: slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom. She leans toward the lens, eyebrows lifting on "Minha filha", right hand gripping the DouraVita pote near her cheek, the corner of her mouth pulling into the beginning of a grin. Left hand off-frame holding the phone; right hand holds product near cheek/face. Dialogue line: "Minha filha — eu preciso te contar uma coisa." Tone: pleasantly surprised. Hard cut to.

Cut 2 (5.0-10.0s) — MACRO TRIPOD: locked-off on tripod, completely static, frozen frame, zero camera movement of any kind, no shake, no drift, no breathing wobble. Extreme close-up of both hands cradling the DouraVita pote forward, her right thumb tracing the "CREATINA" lettering on the label as her left hand steadies the base, label fully facing the lens. The other capsules stay still in the bottle; only the label moves under her thumb. Face partially in frame above, jaw set with quiet conviction. Both hands free on product — locked-off tripod, label faces the lens. Dialogue line: "Mudou minha vida depois dos 65." Tone: pleasantly surprised. Hard cut to.

Cut 3 (10.0-15.0s) — THREE_QUARTER SELFIE: slight natural handheld micro-shake from her grip, breathing wobble only, no panning, no zoom. Waist-up framing reveals her navy cardigan and the kitchen behind her, right arm extending the pote toward the lens in a warm invitation gesture, head tilting right with an open grin landing on direct eye contact. Left hand off-frame holding the phone; right hand extends product toward camera. Dialogue line: "E uma amiga me falou disso aqui." Tone: pleasantly surprised.

Ambient audio: soft kitchen ambience, faint refrigerator hum. No background music, no narration voiceover, no on-screen captions, no text overlay. Lip-sync precise to the spoken words."""


def _self_test() -> int:
    """Run lint against the canonical cadenced example from clips.md."""
    findings = lint(_CADENCED_EXAMPLE)
    v = verdict_of(findings)
    print(render_report(_CADENCED_EXAMPLE, findings))
    print()
    print(f"SELF-TEST verdict: {v}")
    print(f"  word_count: {_word_count(_CADENCED_EXAMPLE)}")
    print(f"  cadenced detected: {_is_cadenced(_CADENCED_EXAMPLE)}")
    return 0 if v in ("PASS", "WARN") else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Pre-flight linter for Wavespeed Seedance 2.0 UGC clip prompts."
    )
    parser.add_argument("prompt", nargs="?", help="Prompt text (or use --file / stdin)")
    parser.add_argument("--file", "-f", help="Read prompt from file")
    parser.add_argument("--json", action="store_true",
                        help="Output JSON with verdict + findings")
    parser.add_argument("--strict", action="store_true",
                        help="Exit non-zero on WARN as well as FAIL")
    parser.add_argument("--self-test", action="store_true",
                        help="Run linter against canonical cadenced example from clips.md")
    args = parser.parse_args()

    if args.self_test:
        return _self_test()

    if args.file:
        prompt = open(args.file, encoding="utf-8").read()
    elif args.prompt:
        prompt = args.prompt
    elif not sys.stdin.isatty():
        prompt = sys.stdin.read()
    else:
        parser.print_help()
        return 2

    findings = lint(prompt)
    v = verdict_of(findings)

    if args.json:
        out = {
            "verdict": v,
            "word_count": _word_count(prompt.strip()),
            "dialogue": _extract_dialog(prompt),
            "findings": [f.to_dict() for f in findings],
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(render_report(prompt, findings))

    if v == "FAIL":
        return 1
    if v == "WARN" and args.strict:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
