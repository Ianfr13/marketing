---
phase: 06-copy-writer-subagent
plan: 01
status: complete
completed: 2026-04-30
requirements:
  - REQ-copy-agent
tags: [compliance, blacklist, regex, anvisa, tdd]
key_files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/copy_compliance.py
    - plugins/nanobanana/tests/copy/__init__.py
    - plugins/nanobanana/tests/copy/test_copy_compliance.py
  modified: []
commits:
  - d91ba03: test(06-01) failing tests for copy_compliance (RED)
  - 5a39a9c: feat(06-01) lib/copy_compliance.py — BR claim blacklist + union helper (GREEN)
test_count_delta: +13
---

# Phase 6 Plan 01: Compliance gate library — Summary

Foundational lib for the copy-writer subagent: hardcoded BR DR-marketing
claim blacklist (12 termos espelhando copy-agent.spec.md §3.1) +
union helper que casa com `produto.compliance.claims_proibidos` +
matcher word-boundary case-insensitive. Pure-Python stdlib (`re`), zero
LLM, zero network. Wave 1 — sem dependências; desbloqueia copy-writer
agent (Wave 2) e `validate_copy_external.py` (Wave 2).

## Tasks completed

### Task 1: Failing tests (RED) — d91ba03

13 tests cobrindo o contrato dos três símbolos públicos:

- Tupla shape + imutabilidade + 12 termos literais (D6-21)
- União com `produto.compliance.claims_proibidos`, lowercased (D6-22)
- Word-boundary anti-falso-positivo: 'curativo' vs 'cura' (D6-23)
- Caveat #4: '100% garantido' multi-word + non-word char
- Type guard em input não-string

Falham com `ModuleNotFoundError: No module named 'lib.copy_compliance'`
no momento do collect — RED gate confirmado antes da implementação.

### Task 2: Implementation (GREEN) — 5a39a9c

`lib/copy_compliance.py` (110 linhas) com:

- `HARDCODED_BLACKLIST_BR: tuple[str, ...]` — 12 termos canônicos
- `_compile(termo)` — `re.compile(rf"\b{re.escape(termo)}\b", re.IGNORECASE)`
- `_BASELINE_PATTERNS` dict pré-compilado no module load (idiom de
  `lib/pii_filter.PII_PATTERNS`)
- `claims_proibidos_efetivos(produto) -> frozenset[str]` — union
  case-normalized; defensivo contra `compliance` ausente, `claims_proibidos:
  None`, e entradas non-string em extras
- `contains_proibido(text, blacklist) -> tuple[bool, str | None]` —
  first-match-wins, raises `TypeError` em input não-string

13/13 tests passam.

## Caveat #4 resolution — '100% garantido' regex anchoring

**Risco identificado em 06-PATTERNS.md:** o termo '100% garantido' contém
`%` (caractere non-word). A estratégia naive `\b{re.escape(termo)}\b`
poderia falhar se o `\b` não ancorasse contra `%`.

**Verificação empírica antes de implementar:**

```python
>>> re.escape('100% garantido')
'100%\\ garantido'
>>> re.compile(r'\b100%\ garantido\b', re.IGNORECASE).search('Oferta 100% garantido aqui')
<re.Match object; span=(7, 21), match='100% garantido'>
```

**Resolução:** as bordas externas do termo são `1` (digit, word char)
e `o` (letter, word char). O `\b` ancora corretamente nessas posições;
o `%` interno é tratado como literal escapado pela `re.escape`. A
estratégia naive funciona — não foi necessário fallback para
lookbehind/ahead com `\S`. A função `_compile` documenta este raciocínio
no docstring.

Caveat resolvido. Test fixture explícita
(`test_contains_proibido_multi_word`) trava a regressão.

## Edge cases cobertos no contrato

| Caso | Esperado | Test |
|------|----------|------|
| Tupla mutation tentativa | `AttributeError` | `test_blacklist_immutable` |
| `produto = {}` | apenas baseline | `test_claims_proibidos_efetivos_missing_compliance` |
| `compliance.claims_proibidos: None` | apenas baseline | `test_claims_proibidos_efetivos_none_extras` |
| Extras case-mixed | tudo lowercased no output | `test_claims_proibidos_efetivos_union` |
| 'curativo' contra 'cura' | (False, None) | `test_contains_proibido_word_boundary_negative` |
| 'cura tudo' contra 'cura' | (True, 'cura') | `test_contains_proibido_word_boundary_positive` |
| 'MILAGROSO' contra 'milagroso' | match (case-insens) | `test_contains_proibido_case_insensitive` |
| '100% garantido' multi-word | match | `test_contains_proibido_multi_word` |
| Input non-string | `TypeError` | `test_contains_proibido_type_error` |

## Test count delta

| File | Tests added |
|------|-------------|
| test_copy_compliance.py | 13 |
| **Total** | **+13** |

Test names: `test_blacklist_is_tuple`, `test_blacklist_contents`,
`test_blacklist_immutable`, `test_claims_proibidos_efetivos_baseline`,
`test_claims_proibidos_efetivos_union`,
`test_claims_proibidos_efetivos_missing_compliance`,
`test_claims_proibidos_efetivos_none_extras`,
`test_contains_proibido_word_boundary_negative`,
`test_contains_proibido_word_boundary_positive`,
`test_contains_proibido_case_insensitive`,
`test_contains_proibido_multi_word`, `test_contains_proibido_type_error`,
`test_contains_proibido_no_match`.

## Verification (per plan §verification)

- `pytest plugins/nanobanana/tests/copy/test_copy_compliance.py -x` →
  13 passed (exit 0).
- `grep -c "100% garantido" lib/copy_compliance.py` → 1 (HARDCODED list).
- `grep -c "claims_proibidos_efetivos" lib/copy_compliance.py` → 3
  (def, docstring, public re-use).
- `grep -c "HARDCODED_BLACKLIST_BR" lib/copy_compliance.py` → 5
  (definition + uso em `_BASELINE_PATTERNS` + 2× `claims_proibidos_efetivos`
  + docstring D6-21 mention).
- `grep -c "^def "` lib/copy_compliance.py → 3 (`_compile`,
  `claims_proibidos_efetivos`, `contains_proibido`).
- Regression: `pytest tests/copy/test_copy_compliance.py tests/research/` →
  210 passed (13 novos + 197 pré-existentes do Phase 5; sem warnings,
  `filterwarnings=error` honrado).

## Deviations from plan

### Rule 3 — Simplification: per-edge boundary heuristic não foi necessária

**Found during:** Task 2, antes de escrever `_compile`.

**Issue:** O plano (linhas 168-174) sugeria uma heurística complexa para
detectar bordas alfanuméricas vs non-word e escolher anchor por lado:

```python
left = r"(?<![\\wÀ-ÿ])" if termo[0].isalnum() or termo[0] not in {"%"} else r""
right = r"(?![\\wÀ-ÿ])" if termo[-1].isalnum() else r""
```

**Verificação:** rodei a estratégia naive `\b{re.escape(termo)}\b` contra
todos os 12 termos da blacklist + os fixtures de teste:

- '100% garantido' (digit→letter edges): match correto
- 'sem efeito colateral' (multi-word, letter edges): match correto
- 'mágico' (acentos): match correto (Python 3 `\w` default já cobre `á`)
- 'cura' vs 'curativo' (anti-false-positive): rejeição correta

**Fix:** Implementei a versão simples. Todos os 12 termos da
HARDCODED_BLACKLIST_BR têm bordas externas alfanuméricas, então `\b`
ancora corretamente. O docstring de `_compile` explica explicitamente
o raciocínio para futuros leitores que olharem o código e questionarem
"isso não devia ter logica especial pra '%'?".

**Impact:** menos código, menos branches, mais legível. A test fixture
`test_contains_proibido_multi_word` é o regression guard contra qualquer
regressão futura.

**Files modified:** `lib/copy_compliance.py` (versão final usa `_compile`
naive + comentário detalhado).

**Commit:** 5a39a9c.

No other deviations. Authentication gates: none.

## TDD Gate Compliance

- RED gate (test commit): d91ba03 ✓
- GREEN gate (feat commit): 5a39a9c ✓
- REFACTOR gate: not needed — initial implementation is the cleanest
  formulation discovered during TDD. No cleanup pass required.

Sequence in git log:
```
5a39a9c feat(06-01): lib/copy_compliance.py — BR claim blacklist + union helper (GREEN)
d91ba03 test(06-01): add failing tests for copy_compliance (RED)
```

Mandatory order respected.

## Self-Check: PASSED

- File `plugins/nanobanana/skills/generate-ad/lib/copy_compliance.py`: FOUND
- File `plugins/nanobanana/tests/copy/__init__.py`: FOUND
- File `plugins/nanobanana/tests/copy/test_copy_compliance.py`: FOUND
- Commit `d91ba03` (Task 1, RED): FOUND
- Commit `5a39a9c` (Task 2, GREEN): FOUND
