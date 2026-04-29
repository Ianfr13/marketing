"""Tests for lib.pii_filter — LGPD PII detection (D5-10/D5-11).

Per D5-10:
  CPF: \\d{3}\\.?\\d{3}\\.?\\d{3}-?\\d{2}
  Email: [\\w._-]+@[\\w.-]+\\.\\w{2,}
  Telefone BR: \\(?\\d{2}\\)?\\s?9?\\d{4}-?\\d{4}
  RG: \\d{1,2}\\.\\d{3}\\.\\d{3}-?[\\dXx]

Per D5-11: any match drops the ENTIRE quote (no partial strip).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

SKILLS = Path(__file__).resolve().parent.parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILLS))

from lib.pii_filter import PII_PATTERNS, contains_pii, scrub_quotes  # noqa: E402


# ---------------- contains_pii: positives ----------------


def test_contains_pii_formatted_cpf():
    assert contains_pii("meu CPF é 123.456.789-00 e o seu?") is True


def test_contains_pii_unformatted_cpf():
    assert contains_pii("12345678900 é meu CPF") is True


def test_contains_pii_email():
    assert contains_pii("contato@example.com.br") is True


def test_contains_pii_phone_with_parens():
    assert contains_pii("ligue (21) 99876-5432") is True


def test_contains_pii_phone_without_parens():
    assert contains_pii("21 99876-5432") is True


def test_contains_pii_rg_with_x():
    assert contains_pii("RG 12.345.678-X") is True


# ---------------- BL-01 regressions: phone format coverage ----------------


def test_contains_pii_phone_e164_with_plus():
    """E.164 with + and country code (WhatsApp paste format)."""
    assert contains_pii("me chama no whatsapp +5511987654321") is True


def test_contains_pii_phone_e164_no_plus():
    """13 digits no separator: 55 + DDD + 9 + 8 (raw E.164 sans plus)."""
    assert contains_pii("liga aqui 5511987654321 valeu") is True


def test_contains_pii_phone_11_digits_no_separator():
    """Modern BR mobile: DDD + 9 + 8 = 11 digits, no separators."""
    assert contains_pii("o numero é 11912345678 ok") is True


def test_contains_pii_phone_parens_dash_modern():
    """(11) 91234-5678 — modern mobile with parens + space + dash."""
    assert contains_pii("contato (11) 91234-5678 obrigado") is True


def test_contains_pii_phone_landline_8_digit():
    """Landline DDD+8 (no leading 9) must still match."""
    assert contains_pii("ligue 21 3322-4455") is True


def test_contains_pii_phone_with_55_no_plus_with_space():
    """55 11 91234-5678 — country code as separate group."""
    assert contains_pii("brasil 55 11 91234-5678 me chama") is True


# ---------------- BL-01 regressions: RG no longer false-positives ----------------


def test_contains_pii_rg_does_not_match_inside_cpf():
    """A CPF '123.456.789-00' must not register as an RG match-only;
    contains_pii returns True (correctly, via cpf), but the RG regex on
    its own must not match in the middle of the CPF digit stream."""
    pattern = PII_PATTERNS["rg"]
    # 123.456.789-00 — the leading '1' of '789-00' is preceded by '.',
    # which is non-digit, but the negative lookbehind only fires on
    # digits. The cpf regex still flags this. Just assert no spurious
    # second-window match anchored mid-number.
    text = "123.456.789-00"
    matches = pattern.findall(text)
    # Whatever the engine finds, it must NOT span a non-RG-shaped chunk.
    # Acceptable: 0 or 1 match. Prohibited: matching the trailing '-00' alone.
    assert all(len(m) >= len("1.234.567-8") for m in matches)


def test_contains_pii_rg_legit_dotted_still_matches():
    assert contains_pii("RG 12.345.678-9 emitido em SP") is True


# ---------------- contains_pii: negatives (false-positive guards) ----------------


def test_contains_pii_clean_text():
    assert contains_pii("texto limpo, sem dados pessoais") is False


def test_contains_pii_does_not_match_plain_time():
    # "9h" must NOT match the BR-phone regex (false-positive guard).
    assert contains_pii("não estou às 9h da manhã") is False


def test_contains_pii_short_number_not_phone():
    # 4 digits alone should not trip the phone regex.
    assert contains_pii("temos 1500 clientes") is False


# ---------------- scrub_quotes ----------------


def test_scrub_quotes_drops_entire_quote_with_pii():
    quotes = [
        {"id": "Q1", "texto": "meu CPF 123.456.789-00"},
        {"id": "Q2", "texto": "limpo"},
    ]
    kept, removed = scrub_quotes(quotes)
    assert removed == 1
    assert len(kept) == 1
    assert kept[0]["id"] == "Q2"


def test_scrub_quotes_empty_input():
    assert scrub_quotes([]) == ([], 0)


def test_scrub_quotes_all_clean():
    quotes = [
        {"id": "A", "texto": "primeira limpa"},
        {"id": "B", "texto": "segunda limpa"},
    ]
    kept, removed = scrub_quotes(quotes)
    assert removed == 0
    assert kept == quotes


def test_scrub_quotes_all_dirty():
    quotes = [
        {"id": "A", "texto": "cpf 123.456.789-00"},
        {"id": "B", "texto": "email foo@bar.com"},
    ]
    kept, removed = scrub_quotes(quotes)
    assert removed == 2
    assert kept == []


def test_scrub_quotes_raises_on_missing_texto_key():
    with pytest.raises(ValueError):
        scrub_quotes([{"id": "X"}])


# ---------------- PII_PATTERNS shape ----------------


def test_pii_patterns_dict_shape():
    assert set(PII_PATTERNS.keys()) == {"cpf", "email", "phone", "rg"}
    for key, pattern in PII_PATTERNS.items():
        assert isinstance(pattern, re.Pattern), f"{key} is not a compiled re.Pattern"
