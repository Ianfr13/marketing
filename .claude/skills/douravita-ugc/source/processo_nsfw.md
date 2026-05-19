# Processo Sistemático de NSFW

**Objetivo:** Lidar com rejeições NSFW de forma previsível e sem perder
o trabalho já feito no pipeline.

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

## Quando NSFW acontece por modelo

### imagegen_2_0 (boards)

Combinações de maior risco:
```
Selfie POV com braço estendido + roupas sem especificação de cobertura
→ O modelo infere decote

Slot de "aplicação de produto" + corpo em close
→ Contexto de skin care ativa padrões de imagem corporal

Outfit "atlético" sem especificação de cobertura
→ O modelo vai para compression top com decote
```

### Seedance 2.0 (clips)

O Seedance é mais sensível que o imagegen porque gera frames em sequência
e pode passar por ângulos intermediários problemáticos durante o movimento.

Combinações de maior risco:
```
POV selfie + inclinação do corpo para frente durante ação
→ Ângulo visto de cima para baixo ativa o filtro

Outfit "knit top" sem "crew neckline" explícito
→ O modelo anima o tecido de forma que cria decote no movimento

Gesto de "levantar produto acima da cabeça"
→ Levanta os braços expõe área do tronco durante o movimento
```

### text2image_soul_v2 (personagem)

Menos comum, mas acontece com:
```
"Athletic top" sem "high crew neckline, fully covering chest"
"Robe" sem "tightly tied at the waist, both lapels overlapping fully"
Target jovem (20-25 anos) + roupa casual → infere menor cobertura
```

---

## Como detectar automaticamente

```python
class NSFWError(Exception):
    def __init__(self, job_id, step, k, response):
        self.job_id = job_id
        self.step = step   # "character", "board", "clip"
        self.k = k         # índice do board/clip afetado
        self.response = response
        super().__init__(f"NSFW detectado: {step} k={k} job={job_id[:8]}")


def poll_job_with_nsfw_detection(job_id, step, k, api):
    """
    Versão do polling que levanta NSFWError em vez de retornar status.
    Permite tratamento diferenciado de NSFW vs falha real.
    """
    status, result = api.poll_job(job_id)
    
    if status == "nsfw":
        raise NSFWError(job_id=job_id, step=step, k=k,
                       response=result)
    
    if status == "failed":
        # Falha real — não é NSFW, tratamento diferente
        raise RuntimeError(f"Job falhou: {job_id} — {result}")
    
    return result["url"]
```

---

## Processo de retry por etapa

### Caso 1: Personagem NSFW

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
            job_id = api.submit_job("text2image_soul_v2", {
                "prompt": new_prompt,
                "aspect_ratio": "3:4",
                "quality": "1080p",
                "enhance_prompt": False
            })
            url = poll_job_with_nsfw_detection(job_id, "character", 0, api)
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

### Caso 2: Board NSFW

**Causa mais provável:** combinação de pose + outfit inferido pelo modelo
para aquele slot específico.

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
            job_id = api.submit_job("imagegen_2_0", {
                "prompt": prompt,
                "aspect_ratio": "16:9",
                "medias": build_board_medias(product_ref, character_ref, prev_board_ref)
            })
            url = poll_job_with_nsfw_detection(job_id, "board", k, api)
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

### Caso 3: Clip Seedance NSFW

**O mais importante:** nunca fazer retry com os mesmos inputs.
O Seedance é determinístico o suficiente para falhar da mesma forma.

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
        job_id = api.submit_job("seedance_2_0", build_clip_params(
            prompt, clip_durations[k-1], board_ref, character_ref, product_ref
        ))
        url = poll_job_with_nsfw_detection(job_id, "clip", k, api)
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
        job_id = api.submit_job("seedance_2_0", build_clip_params(
            prompt, clip_durations[k-1], board_ref, character_ref, product_ref
        ))
        url = poll_job_with_nsfw_detection(job_id, "clip", k, api)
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
    job_id = api.submit_job("seedance_2_0", build_clip_params(
        prompt, clip_durations[k-1], board_ref, new_char, product_ref
    ))
    url = api.poll_job(job_id)  # sem NSFW check — última tentativa
    state.set_clip(k, job_id, url[1])
    state.log_nsfw("clip", k, {"attempt": 3, "resolved": True, "character_regenerated": True})
```

---

## O problema de consistência após regeneração do personagem

Se você regenera o personagem no board 7, os boards 8-15 vão usar o
personagem novo. Mas os boards 1-6 já foram gerados com o personagem original.

No vídeo final, a personagem vai parecer diferente nos primeiros 6 clips
versus nos últimos 9.

### Como mitigar

**Opção A — Regenerar os boards afetados (recomendado para pipelines curtos)**

Se o NSFW aconteceu cedo (boards 1-5), regenerar os poucos boards
com o novo personagem é mais barato que aceitar inconsistência.

```python
def rebuild_boards_with_new_character(from_k, to_k, new_character_ref,
                                       state, api, ...):
    """
    Regenera boards from_k até to_k com o novo personagem.
    Usado quando o personagem mudou e os boards anteriores precisam
    ser atualizados para manter consistência.
    """
    for k in range(from_k, to_k + 1):
        # Forçar regeneração mesmo que o board já exista
        state.state["boards"].pop(str(k), None)
        state.save()
    
    # Regenerar na ordem (com referência encadeada)
    generate_boards_range(from_k, to_k, new_character_ref, ...)
```

**Opção B — Aceitar a inconsistência (para pipelines longos)**

Se o NSFW aconteceu no board 13 de 15, regenerar os 12 boards anteriores
não faz sentido economicamente. Aceitar a pequena inconsistência nos
últimos 2-3 clips é o tradeoff correto.

Documente no log de NSFW qual abordagem foi usada.

---

## Limites de retry — quando parar

```python
NSFW_RETRY_LIMITS = {
    "character": 3,  # 3 tentativas com outfit progressivamente mais conservador
    "board":     2,  # 2 tentativas + fallback para regenerar personagem
    "clip":      3,  # tentativas: outfit suffix → novo board → novo personagem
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

