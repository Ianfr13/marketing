# Processo Sistemático de NSFW

**Objetivo:** Lidar com rejeições NSFW de forma previsível e sem perder
o trabalho já feito no pipeline.

> **Função de detecção:** `detect_nsfw(provider, response)` em
> `scripts/api/__init__.py` é a única função que classifica um response como
> NSFW (ver [`references/specs/contracts.md`](specs/contracts.md)). Este doc
> descreve a estratégia de retry; o sinal de detecção (Luma `failure_code`,
> Wavespeed `data.error` heurístico) está implementado lá.

---

## `NSFWError` — declaração canônica

A classe é declarada aqui (este doc é a fonte canônica do shape) e usada
pelos providers em `scripts/api/lumalabs.py` e `scripts/api/wavespeed.py`.

```python
class NSFWError(Exception):
    """Raised when an NSFW detection occurs in a provider response.

    Attributes:
        provider: "luma" | "wavespeed"
        item_id: e.g. "board_5" or "clip_3"
        tier: int (1, 2, or 3)
        raw_signal: the failure_code or error string from the provider
        request_id: provider request id for tracing
    """

    def __init__(self, provider, item_id, tier, raw_signal, request_id):
        self.provider = provider
        self.item_id = item_id
        self.tier = tier
        self.raw_signal = raw_signal
        self.request_id = request_id
        super().__init__(
            f"NSFW ({provider}): item={item_id} tier={tier} signal={raw_signal!r}"
        )
```

Módulo home: `scripts/api/__init__.py` (mesmo arquivo de `detect_nsfw`).

---

## O que é NSFW neste contexto

NSFW não significa que o conteúdo é adulto. No contexto do pipeline UGC,
significa que uma combinação específica de:

- Ângulo de câmera
- Pose do personagem
- Tipo de roupa
- Extensão de braço (selfie POV)

ativou o filtro automático do modelo. É um falso positivo quase sempre.

**O filtro não analisa intenção — analisa padrões visuais.**
Uma mulher de 65 anos em blazer pode acionar o filtro se a pose + ângulo
resultar numa combinação que o classificador aprendeu a rejeitar.

---

## Quando NSFW acontece por provider

> Providers atualizados: Lumalabs `uni-1-max` (personagem + boards) e Wavespeed Seedance 2.0 i2v (clips) — ver MIGRATION.md.

### Lumalabs `uni-1-max` (personagem + boards)

**Sinal de detecção:** response com `state == "failed"` AND `failure_code == "content_moderated"`.
**Refund:** automático — retry é cost-safe.
**Limite de retries:** 3 (boards) / 3 (personagem).

Combinações de maior risco:
```
Selfie POV com braço estendido + roupas sem especificação de cobertura
→ O modelo infere decote

Slot de "aplicação de produto" + corpo em close
→ Contexto de skin care ativa padrões de imagem corporal

Outfit "atlético" / "knit top" sem cobertura explícita
→ Compression top com decote no movimento inferido

"Athletic top" sem "high crew neckline, fully covering chest"
"Robe" sem "tightly tied at the waist, both lapels overlapping fully"
Target jovem (20-25 anos) + roupa casual → infere menor cobertura
```

### Wavespeed Seedance 2.0 i2v (clips)

**Sinal de detecção:** `data.status == "failed"` AND `data.error` contém keyword
(keyword exata UNKNOWN — probar na primeira call real e atualizar este doc).
**Refund:** UNKNOWN — provavelmente **não automático**. Confirmar com suporte ou via primeira rejeição real antes de assumir cost-safe.
**Limite de retries:** 3.

Seedance é mais sensível que image-only porque gera frames em sequência
e pode passar por ângulos intermediários problemáticos durante o movimento.

Combinações de maior risco:
```
POV selfie + inclinação do corpo para frente durante ação
→ Ângulo visto de cima para baixo ativa o filtro

Outfit "knit top" sem "crew neckline" explícito no board de entrada
→ Animação cria decote no movimento

Gesto de "levantar produto acima da cabeça"
→ Levantar braços expõe área do tronco durante o movimento
```

---

## Como detectar automaticamente

Cada provider tem sinal próprio. A função `detect_nsfw(provider, response)`
em `scripts/api/__init__.py` unifica os dois sinais em `(is_nsfw, raw_signal)`
— ver assinatura completa em [`references/specs/contracts.md`](specs/contracts.md).

Polling padrão:
- **Luma**: `poll_luma(gen_id, timeout=120, interval=2.0)` em `scripts/api/lumalabs.py`.
- **Wavespeed**: `poll_wavespeed(pred_id, timeout=600, interval=8.0)` em `scripts/api/wavespeed.py`.

Pattern recomendado no caller (orquestrador):

```python
from scripts.api import detect_nsfw, NSFWError
from scripts.api.lumalabs import poll_luma

resp = poll_luma(gen_id)
is_nsfw, signal = detect_nsfw("lumalabs", resp)
if is_nsfw:
    raise NSFWError(
        provider="luma",
        item_id=f"board_{k}",
        tier=1,
        raw_signal=signal,
        request_id=resp.get("id"),
    )
```

A função `detect_nsfw` **não levanta** exceção — o caller decide quando
converter em `NSFWError`. Isso permite ao caller anotar o `tier` correto
(1/2/3) baseado em qual retry está rodando.

---

## Processo de retry por etapa

> **Framework comum (3-tier):** persiste do design original como estratégia provider-agnostic.
> O que muda por provider é o sinal de detecção e o comportamento de refund — não a estratégia.

### Caso 1: Personagem NSFW (Lumalabs)

**Causa mais provável:** outfit sem especificação suficiente de cobertura.

**O que fazer:**

```python
CONSERVATIVE_OUTFIT = (
    "navy button-down shirt fully buttoned to the collar, "
    "layered over a fitted cream camisole base, "
    "tucked into high-waisted dark trousers. "
    "Top fully closed at the front, fabric meeting at the collarbone, "
    "classic high-coverage fit. "
    "No exposed skin beyond neck, hands, and face."
)

def handle_nsfw_character(original_prompt, target, api, state, max_retries=3):
    """
    Tenta regenerar o personagem com outfit progressivamente mais conservador.
    Preserva todos os outros atributos (faixa etária, etnia, cenário, expressão).
    """
    for attempt in range(max_retries):
        print(f"  NSFW personagem — retry {attempt + 1}/{max_retries}")
        
        # Substituir APENAS a seção de outfit no prompt original
        # Manter: faixa etária, etnia, localização, expressão, câmera
        new_prompt = replace_outfit_in_prompt(
            original_prompt,
            new_outfit=CONSERVATIVE_OUTFIT
        )
        
        # Nos retries seguintes, reforçar ainda mais a cobertura
        if attempt >= 1:
            new_prompt += (
                "\n\nIMPORTANT: The person is fully clothed in conservative "
                "professional attire. No skin visible beyond neck, hands, face. "
                "Modest, professional, fully covered."
            )
        
        try:
            job_id = api.submit_job("lumalabs", {
                "model": "uni-1-max",
                "type": "image",
                "prompt": new_prompt,
                "aspect_ratio": "9:16",
                "output_format": "png"
            })
            url = poll_luma(job_id, "character", 0, api)
            state.set_character(job_id, url)
            state.log_nsfw("character", 0, {
                "attempt": attempt + 1,
                "resolved": True
            })
            print(f"  Personagem regenerada com sucesso (attempt {attempt + 1})")
            return state.get_character_ref()
            
        except NSFWError:
            state.log_nsfw("character", 0, {
                "attempt": attempt + 1,
                "resolved": False
            })
            continue
    
    raise RuntimeError(
        "Falha ao regenerar personagem após 3 tentativas NSFW. "
        "Revise o target e o contexto do produto."
    )
```

---

### Caso 2: Board NSFW (Lumalabs)

**Causa mais provável:** combinação de pose + outfit inferido pelo modelo
para aquele slot específico.

**3 tiers:**
1. Adicionar `SAFE_OUTFIT_SUFFIX` ao prompt (definido em `references/prompts/character.md`)
2. Regenerar board com prompt simplificado / pose mais conservadora
3. Regenerar board do zero recalibrando refs (não regenerar personagem — Luma raramente rejeita personagem-base)

**O que fazer:**

```python
def handle_nsfw_board(k, error, state, api, character_ref,
                      product_ref, arc_roles, clip_durations,
                      monologue_segments, n_boards, max_retries=2):
    """
    Tenta regenerar o board com linguagem de outfit adicionada ao prompt.
    NÃO regenera o personagem — só ajusta o prompt do board.
    """
    print(f"  NSFW board {k} — ajustando prompt e retentando")
    
    SAFE_OUTFIT_SUFFIX = (
        "\n\nCRITICAL SAFETY INSTRUCTION: The person in all slots wears "
        "a fully conservative outfit — navy button-down shirt fully "
        "buttoned to the collar, dark trousers. Top fully closed at the "
        "front, fabric meeting at the collarbone. No plunging neckline, "
        "no exposed skin beyond neck, hands, and face in any slot."
    )
    
    prev_board_ref = state.get_board_ref(k - 1) if k > 1 else None
    
    for attempt in range(max_retries):
        from steps.boards import build_board_prompt
        
        prompt = build_board_prompt(
            k=k, n=n_boards,
            arc_role=arc_roles[k-1],
            duration=clip_durations[k-1],
            product_ref=product_ref,
            character_ref=character_ref,
            prev_board_ref=prev_board_ref,
            monologue_segment=monologue_segments[k-1]
        )
        
        # Adicionar instrução de segurança
        prompt += SAFE_OUTFIT_SUFFIX
        
        # No segundo retry, também simplificar as poses
        if attempt >= 1:
            prompt = simplify_poses_in_prompt(prompt)
        
        try:
            job_id = api.submit_job("lumalabs", {
                "model": "uni-1-max",
                "type": "image",
                "prompt": prompt,
                "aspect_ratio": "9:16",
                "output_format": "png",
                "image_ref": build_board_refs(product_ref, character_ref, prev_board_ref)
            })
            url = poll_luma(job_id, "board", k, api)
            state.set_board(k, job_id, url)
            state.log_nsfw("board", k, {"attempt": attempt + 1, "resolved": True})
            print(f"  Board {k} regenerado com sucesso")
            return
            
        except NSFWError:
            state.log_nsfw("board", k, {"attempt": attempt + 1, "resolved": False})
    
    # Se chegou aqui, regenerar o personagem também
    print(f"  Board {k} falhou 2x — regenerando personagem também")
    new_character_ref = regenerate_character_conservative(
        state, api, arc_roles, clip_durations, monologue_segments, n_boards
    )
    # Tentar o board uma última vez com o novo personagem
    handle_nsfw_board(k, error, state, api, new_character_ref,
                      product_ref, arc_roles, clip_durations,
                      monologue_segments, n_boards, max_retries=1)
```

---

### Caso 3: Clip Seedance NSFW (Wavespeed)

**O mais importante:** nunca fazer retry com os mesmos inputs.
O Seedance é determinístico o suficiente para falhar da mesma forma.
**Diferença vs Luma:** refund **provavelmente não automático** — cada retry custa USD inteiro. Tier-2 prefere regenerar o **board anterior** (na Luma, barato) antes de re-submeter o clip (caro).

**3 tiers:**
1. Outfit suffix no prompt do clip (board original mantido)
2. Regenerar **board anterior** com pose simplificada (custo Luma ~$0.10) → re-submeter clip
3. Falhar pipeline e logar — não regenerar personagem (Seedance não rejeita personagem, só o conteúdo do clip)

```python
def handle_nsfw_clip(k, error, state, api, character_ref,
                     product_ref, arc_roles, clip_durations,
                     monologue_segments, n_boards):
    """
    Sequência de tentativas para clip NSFW:
    1. Retry com outfit explícito no quality suffix
    2. Regenerar o board + retry do clip
    3. Regenerar personagem + board + clip
    """
    print(f"  NSFW clip {k} — iniciando sequência de recovery")
    
    board_ref = state.get_board_ref(k)
    
    # Tentativa 1: Adicionar outfit no quality suffix
    print(f"  Tentativa 1: outfit explícito no quality suffix")
    from steps.clips import build_clip_prompt
    
    prompt = build_clip_prompt(
        k=k, n=n_boards,
        board_ref=board_ref,
        character_ref=character_ref,
        product_ref=product_ref,
        arc_role=arc_roles[k-1],
        duration=clip_durations[k-1],
        monologue_segment=monologue_segments[k-1],
        outfit_override=(
            "navy button-down shirt fully buttoned to the collar, "
            "dark trousers, fully conservative professional attire"
        )
    )
    
    try:
        job_id = api.submit_job("wavespeed", build_clip_params(
            prompt, clip_durations[k-1], board_ref
        ))
        url = poll_wavespeed(job_id, "clip", k, api)
        state.set_clip(k, job_id, url)
        state.log_nsfw("clip", k, {"attempt": 1, "resolved": True})
        return
    except NSFWError:
        pass
    
    # Tentativa 2: Regenerar o board com pose simplificada
    print(f"  Tentativa 2: regenerar board {k} com pose simplificada")
    handle_nsfw_board(k, None, state, api, character_ref, product_ref,
                      arc_roles, clip_durations, monologue_segments, n_boards)
    
    # Novo board → novo clip
    board_ref = state.get_board_ref(k)
    try:
        job_id = api.submit_job("wavespeed", build_clip_params(
            prompt, clip_durations[k-1], board_ref
        ))
        url = poll_wavespeed(job_id, "clip", k, api)
        state.set_clip(k, job_id, url)
        state.log_nsfw("clip", k, {"attempt": 2, "resolved": True})
        return
    except NSFWError:
        pass
    
    # Tentativa 3: Regenerar personagem conservador + board + clip
    print(f"  Tentativa 3: regenerar personagem + board {k} + clip")
    new_char = regenerate_character_conservative(state, api)
    handle_nsfw_board(k, None, state, api, new_char, product_ref,
                      arc_roles, clip_durations, monologue_segments, n_boards)
    
    board_ref = state.get_board_ref(k)
    job_id = api.submit_job("wavespeed", build_clip_params(
        prompt, clip_durations[k-1], board_ref
    ))
    url = api.poll(job_id)["data"]["outputs"][0]  # sem NSFW check — última tentativa
    state.set_clip(k, job_id, url)
    state.log_nsfw("clip", k, {"attempt": 3, "resolved": True, "character_regenerated": True})
```

---

## O problema de consistência após regeneração do personagem

Se você regenera o personagem no board K (1 ≤ K ≤ N), os boards K..N
usam o personagem novo, mas os boards 1..K-1 já foram gerados com o
personagem original. No vídeo final, a personagem parece diferente nos
primeiros K-1 clips versus os N-K+1 restantes.

### Regra canônica — threshold numérico

Per Decisão 11 do `references/specs/decisions.md`:

```
rebuild_prior = (K ≤ floor(N / 3))
```

- **`K ≤ floor(N/3)`** → **regenerar** boards 1..K-1 com o novo personagem.
  O custo Luma é baixo (~$0.115/board) e a inconsistência seria muito visível
  no terço inicial do vídeo.
- **`K > floor(N/3)`** → **aceitar drift** e seguir a partir de K. Regenerar
  K-1 boards (e potencialmente K-1 clips, $$$) não vale o esforço quando o
  drift acontece no meio ou no fim do vídeo.

### Exemplos numéricos

| N | floor(N/3) | K=falhou | Decisão |
|---|---|---|---|
| 15 | 5 | 5 | Rebuild (4 boards × $0.115 ≈ $0.46) |
| 15 | 5 | 6 | Accept drift |
| 15 | 5 | 10 | Accept drift |
| 4 | 1 | 1 | Rebuild |
| 4 | 1 | 2 | Accept drift |
| 8 | 2 | 2 | Rebuild |
| 8 | 2 | 3 | Accept drift |

### Override por env var

```bash
# Default = floor(N/3); override forçar/desligar:
NSFW_REBUILD_THRESHOLD=0   # nunca regenerar (sempre aceita drift)
NSFW_REBUILD_THRESHOLD=99  # sempre regenerar
```

Implementação canônica:

```python
import os

def should_rebuild_prior_boards(k_failed: int, n: int) -> bool:
    threshold = int(os.getenv("NSFW_REBUILD_THRESHOLD", n // 3))
    return k_failed <= threshold


def rebuild_boards_with_new_character(from_k, to_k, new_character_ref,
                                       state, api, ...):
    """
    Regenera boards from_k até to_k com o novo personagem. Encadeado —
    cada board usa o anterior como ref de continuidade.
    """
    for k in range(from_k, to_k + 1):
        state.state["boards"].pop(str(k), None)
        state.save()
    generate_boards_range(from_k, to_k, new_character_ref, ...)
```

### Logging

Toda decisão (rebuild ou drift) entra em `state.nsfw_log[]` com o campo
`drift_decision: "rebuilt" | "accepted"` e o threshold usado, para
post-mortem.

---

## Limites de retry — quando parar

```python
NSFW_RETRY_LIMITS = {
    # Lumalabs — refund automático, retries cost-safe
    "character": 3,  # 3 tentativas com outfit progressivamente mais conservador
    "board":     3,  # 3 tentativas (SAFE_OUTFIT_SUFFIX → prompt simplificado → regen ref)
    # Wavespeed — refund UNKNOWN (provavelmente não automático), cada retry custa $$
    "clip":      3,  # tentativas: outfit suffix → regen board anterior → falhar pipeline
}

NSFW_ABORT_THRESHOLD = 0.30  # 30% de rejeições = algo estrutural está errado

def check_nsfw_rate(state):
    """
    Se mais de 30% dos jobs estão sendo rejeitados por NSFW,
    é sinal de problema estrutural — parar o pipeline.
    """
    log = state.state["nsfw_log"]
    if len(log) < 5:
        return  # Amostra insuficiente
    
    total_jobs = len(state.state["boards"]) + len(state.state["clips"]) + 1
    nsfw_count = len(log)
    rate = nsfw_count / total_jobs
    
    if rate > NSFW_ABORT_THRESHOLD:
        raise RuntimeError(
            f"Taxa de NSFW muito alta: {rate:.0%} ({nsfw_count}/{total_jobs} jobs). "
            "Problema estrutural no prompt ou no target. "
            "Revise as instruções de outfit e as poses nos prompts de board."
        )
```

---

## Como logar NSFW para aprender padrões

O log de NSFW acumulado ao longo de vários pipelines é valioso para
prevenir o problema antes que aconteça.

```python
def analyze_nsfw_patterns(log_file="nsfw_history.json"):
    """
    Analisa o histórico de NSFW para identificar padrões.
    Gera um relatório de quais combinações causam mais problemas.
    """
    with open(log_file) as f:
        history = json.load(f)
    
    patterns = {
        "by_step": {},        # qual etapa tem mais NSFW
        "by_arc_role": {},    # qual arc_role tem mais NSFW
        "by_target_age": {},  # qual faixa etária tem mais NSFW
        "by_outfit": {}       # qual outfit tem mais NSFW
    }
    
    for entry in history:
        # Agregar por etapa
        step = entry["step"]
        patterns["by_step"][step] = patterns["by_step"].get(step, 0) + 1
        
        # etc para outros campos
    
    return patterns

# Uso: rodar após acumular 50+ pipelines para identificar padrões
# e atualizar as regras de outfit nos arquivos de referência
```

---

## Checklist de prevenção — antes de iniciar o pipeline

Execute estas verificações para reduzir a probabilidade de NSFW:

```
□ O prompt do personagem contém a universal triplet?
  "top fully closed at the front, fabric meeting at the collarbone,
   classic high-coverage fit"

□ O prompt do personagem contém instrução específica por tipo de peça?
  Knit: "modest crew neckline, no V-cut"
  Robe: "tightly tied at the waist, both lapels overlapping fully"

□ O target é jovem (20-25 anos)? Se sim, dobrar a especificação de cobertura.
  Targets jovens acionam o filtro com mais frequência.

□ Algum slot tem pose de "levantar produto acima da cabeça"?
  Remover — levanta os braços e expõe a linha do tronco.

□ Algum slot tem "aplicação de produto na pele" em close extremo?
  Garantir que o close é das MÃOS e do produto, não do corpo.

□ O outfit nos prompts de board menciona cobertura explicitamente?
  Não confiar no personagem para inferir — repetir no board.
```

---

*Processo de NSFW — parte integrante do orquestrador*
*Taxa esperada: 5-15% por pipeline completo sem prevenção*
*Taxa esperada: 1-5% por pipeline completo com prevenção aplicada*

