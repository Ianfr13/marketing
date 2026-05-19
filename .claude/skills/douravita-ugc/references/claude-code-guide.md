# Guia de Implementação — Skill UGC Flow no Claude Code

> Provider stack: Lumalabs uni-1-max + Wavespeed Seedance 2.0. Ver MIGRATION.md.

**Objetivo:** Replicar o pipeline ugc-flow (talking-head UGC review com personagem IA, boards, clips Seedance, montagem final) como skill operável via Claude Code.

---

## Visão Geral da Arquitetura

O pipeline tem 9 etapas sequenciais com paralelismo interno em 3 pontos:

```
Brief + Produto
      │
      ▼
[1] Análise do Produto (visual ou URL)
      │
      ▼
[2] Geração do Personagem (Soul 2.0) ← se não houver foto de pessoa
      │
      ▼
[3] Variety Roll (8 inteiros aleatórios → prompt do personagem)
      │
      ▼
[4] Monólogo completo (N segmentos × 3 slots)
      │
      ▼
[5] Board 1 gerado solo
      │
      ▼
[6] Boards 2–N em lotes paralelos (cada lote referencia o board anterior)
      │
      ▼
[7] Clips Seedance em lotes paralelos (limite: 8 concurrent)
      │
      ▼
[8] Download dos clips para disco
      │
      ▼
[9] Montagem ffmpeg + SRT (opcional)
```

---

## Pré-requisitos

### APIs necessárias
- **Lumalabs API** — geração de personagem + boards (modelo `uni-1-max`)
  - Endpoint: `https://api.lumalabs.ai` (cliente em `api/lumalabs.py`)
- **Wavespeed API** — geração de clips (Seedance 2.0 i2v)
  - Endpoint: `https://api.wavespeed.ai` (cliente em `api/wavespeed.py`)
- **OpenRouter** (opcional) — para geração do monólogo via LLM se não quiser escrever manualmente

### Ferramentas locais
```bash
# ffmpeg — montagem de vídeo
brew install ffmpeg          # macOS
apt install ffmpeg           # Ubuntu/Debian

# Python 3.10+
python3 --version

# curl — download de clips
curl --version
```

### Variáveis de ambiente
```bash
LUMA_AGENTS_API_KEY=...        # Lumalabs (character + boards)
WAVESPEED_KEY=...              # Wavespeed Seedance 2.0 (clips)
OPENROUTER_API_KEY=sk-or-...   # opcional (monólogo via LLM)
```

---

## Estrutura de Pastas do Projeto

```
ugc-skill/
├── skill.py              # orquestrador principal
├── steps/
│   ├── analyze_product.py
│   ├── generate_character.py
│   ├── write_monologue.py
│   ├── generate_boards.py
│   ├── generate_clips.py
│   └── montage.py
├── prompts/
│   ├── character_prompt.md      # template do prompt Soul 2.0
│   ├── board_prompt.md          # template do prompt imagegen_2_0
│   ├── clip_prompt.md           # template do prompt Seedance 2.0
│   └── monologue_prompt.md      # template para o LLM escrever o monólogo
├── config/
│   ├── product_tiers.json       # matriz tier × categoria × localização
│   ├── variety_pools.json       # pools de variação do personagem
│   └── arc_roles.json           # arc roles por N boards
├── output/                      # gerado automaticamente
│   ├── clip_1.mp4 ... clip_N.mp4
│   ├── final.mp4
│   └── subs.srt
└── README.md
```

---

## Etapa 1 — Análise do Produto

### O que determina
- Categoria do produto (suplemento, cosmético, alimento, tech, etc.)
- Tier (luxury / premium / drugstore)
- Localização do cenário
- Outfit base do personagem
- Mecânica de uso (como o produto é fisicamente usado)

### Regras de negócio
```python
TIER_SIGNALS = {
    "luxury": [
        "embalagem de vidro pesado",
        "tipografia em preto/ouro/prata",
        "design minimalista refinado",
        "marcas conhecidas de luxo"
    ],
    "premium": [
        "embalagem plástica limpa e considerada",
        "tipografia contida",
        "niche ou apothecary feel"
    ],
    "drugstore": [
        "embalagem plástica colorida",
        "claims em texto grande",
        "energia de prateleira de supermercado"
    ]
}

# Se não conseguir determinar → default: premium
# Nunca downgrade para drugstore na dúvida
```

### Matriz Categoria × Tier → Localização

```python
LOCATION_MATRIX = {
    ("supplements", "*"):     "cozinha moderna (post-workout context) OU home gym",
    ("protein", "*"):         "cozinha moderna OU home gym",
    ("cosmetics", "luxury"):  "quarto estiloso com móveis designer",
    ("cosmetics", "premium"): "banheiro moderno e limpo",
    ("cosmetics", "drugstore"):"banheiro comum, feel cotidiano",
    ("skincare", "luxury"):   "banheiro spa — mármore, latão, plantas",
    ("skincare", "premium"):  "banheiro moderno, fixtures matte",
    ("food", "*"):            "cozinha moderna",
    ("tech", "*"):            "home desk ou sala de estar",
    ("fashion", "*"):         "quarto ou closet",
}

# Fallback universal: cozy home, quarto ou sala, outfit casual
```

### Mecânica de uso por tipo de produto
```python
USAGE_MECHANICS = {
    "powder_supplement": "colher medidora → misturar em líquido",
    "perfume":           "segurar base → levantar tampa → pressionar bico → névoa no pulso",
    "serum_dropper":     "segurar frasco → desenroscar conta-gotas → espremer bulbo → gotas nos dedos",
    "cream_jar":         "segurar base → girar tampa → scoop com dedo",
    "pump_bottle":       "segurar base → pressionar bomba → produto na palma",
    "lipstick":          "segurar base → puxar tampa → girar base → passar nos lábios",
    "capsule":           "abrir frasco → pegar cápsula → engolir",
    "food":              "abrir embalagem → morder/beber/servir naturalmente",
}
```

---

## Etapa 2 — Variety Roll (anti-viés do LLM)

### Por que é obrigatório
Sem isso, o LLM sempre gera a mesma personagem: jovem, loira, cabelo ondulado, proporcional. Execute sempre antes de compor o prompt.

### Implementação
```python
import secrets

def variety_roll():
    """
    Gera 8 inteiros aleatórios via entropia criptográfica do OS.
    Cada inteiro mapeia para um eixo de variação do personagem.
    """
    return [secrets.randbelow(100) for _ in range(8)]

def apply_rolls(rolls, user_overrides):
    """
    Mapeia rolls para pools de variação.
    User overrides sempre ganham sobre o roll.
    """
    pools = {
        "age_band": ["early 20s", "mid 20s", "late 20s", "early 30s"],
        "hair_color": [
            "warm honey blonde", "cool ash blonde", "chestnut", "espresso",
            "soft brown", "jet black", "deep auburn", "copper", "platinum",
            "honey balayage", "money-piece highlights", "vivid green",
            "vivid pink", "pastel lavender"
        ],
        "hair_style": [
            "shoulder-length wavy", "long sleek straight", "long with soft waves",
            "medium with curtain bangs", "sleek bob chin-length", "pixie cut",
            "wolf cut", "claw-clip slicked back", "messy low bun",
            "half-up half-down", "boxer braids", "high ponytail",
            "dreadlocks locs", "shaved buzz cut"
        ],
        "build_vibe": ["athletic toned", "soft natural", "average proportional", "petite", "tall everyday"],
        "distinctive_feature": [
            "clean no feature", "natural freckles across cheekbones", "delicate nose stud",
            "small lip ring", "eyebrow piercing", "septum ring",
            "dimples", "gap teeth", "subtle beauty mole on cheek"
        ],
        "makeup_register": [
            "bare-skin no-makeup", "casual natural", "glowy with mascara only",
            "soft brown smoky eye", "playful winged liner", "bold colored eyeliner accent",
            "inner-corner glitter highlight", "graphic blush draped across cheekbones",
            "glossy lip with neutral face"
        ],
        "ethnicity_pool": [
            "fair European", "warm Mediterranean", "East Asian", "South Asian",
            "Latina", "mixed", "Middle Eastern", "Slavic"
        ],
        "outfit_register": [
            "streetwear-oversized", "preppy equestrian", "Y2K-coded", "quiet-luxury",
            "coastal-minimal", "sporty-jersey", "editorial-blazer-cool",
            "boho-soft", "leather-grit", "clean-minimalist"
        ]
    }

    result = {}
    axes = list(pools.keys())
    for i, axis in enumerate(axes):
        if axis in user_overrides:
            result[axis] = user_overrides[axis]  # override do usuário sempre ganha
        else:
            pool = pools[axis]
            result[axis] = pool[rolls[i] % len(pool)]

    return result
```

---

## Etapa 3 — Geração do Personagem (Soul 2.0)

### Regras críticas do prompt

```
OBRIGATÓRIO em todo prompt de personagem:
- "with high model facial features"
- "symmetrical features"
- "well-proportioned figure"
- "natural skin texture"

NUNCA incluir no prompt:
- Produtos ou objetos nas mãos
- "golden hour" / "warm sunset" / "amber cast"
- "glowing skin" / "flawless skin" / "radiant complexion"
- "poised" / "elegant stance" / "graceful posture"
- "warm smile at the camera"
- Qualquer menção a câmera, tripé, iluminação profissional

SEMPRE incluir no closing block:
"Self-portrait selfie shot on iPhone front-facing camera held by the subject
at arm's length — head and shoulders fill the frame, casual handheld framing,
slight natural tilt, slightly off-center, slightly imperfect, not posed.
Phone-sensor grain and realistic skin texture preserved, no retouch,
no smooth-skin filter. Authentic UGC creator phone selfie,
NOT editorial portrait, NOT fashion magazine."
```

### Modéstia de outfit — obrigatória
```
SEMPRE adicionar ao outfit:
"top fully closed at the front, fabric meeting at the collarbone,
classic high-coverage fit"

POR TIPO DE PEÇA:
- Botton-down/camisa: "fully buttoned to at least the second-from-top button"
- Knit/sweater: "modest crew or scoop neckline, no V-cut"
- Blusa: "modest closed neckline, no plunging V, no deep décolletage"
- Robe/kimono: "tightly tied at the waist with sash visible, both lapels overlapping fully"
- Top atlético: "high crew or modest scoop neckline, fully covering chest"
- NUNCA: tank top ou camiseta de alça como peça única (só como camada sob blazer/cardigan)
```

**Por que modéstia é obrigatória:** imagegen_2_0 e Seedance 2.0 têm filtros NSFW automáticos. Roupas com decote profundo ou peças ajustadas em certas poses acionam esses filtros e cancelam o job silenciosamente. Linguagem explícita de cobertura previne isso.

### Parâmetros da API
```python
CHARACTER_PARAMS = {
    "model": "text2image_soul_v2",
    "aspect_ratio": "3:4",
    "quality": "1080p",
    "enhance_prompt": False  # NUNCA True — o enhancer reescreve e degrada
}
```

---

## Etapa 4 — Cálculo de Duração e Arc Roles

```python
import math

def calculate_boards(total_duration_seconds):
    """
    Retorna: n_boards, lista de durações por clip, arc_role por board
    """
    D = total_duration_seconds
    
    if D <= 15:
        n = 1
        durations = [D]
    elif D <= 19:
        n = 2
        durations = [D - 4, 4]
    elif D <= 30:
        n = 2
        durations = [15, D - 15]
    elif D <= 45:
        n = 3
        durations = [15, 15, D - 30]
    elif D <= 60:
        n = 4
        durations = [15, 15, 15, D - 45]
    else:
        n = math.ceil(D / 15)
        durations = [15] * (n - 1) + [D - 15 * (n - 1)]
        # Garantir que o último clip tem pelo menos 4s
        if durations[-1] < 4:
            durations[-2] += durations[-1]
            durations = durations[:-1]
            n -= 1

    # Arc roles
    arc_roles = assign_arc_roles(n)
    
    return n, durations, arc_roles

def assign_arc_roles(n):
    if n == 1:
        return ["FULL_ARC"]
    elif n == 2:
        return ["HOOK+SETUP", "APPLY+CLOSER"]
    elif n == 3:
        return ["HOOK", "MAIN", "CLOSER"]
    elif n == 4:
        return ["HOOK", "REVEAL", "APPLY", "CLOSER"]
    else:
        # N > 4: primeiro = HOOK, último = CLOSER, meio = MAIN
        middle = ["MAIN"] * (n - 2)
        # Distribuir REVEAL e APPLY nos boards do meio
        if len(middle) >= 2:
            middle[0] = "REVEAL"
            middle[-1] = "APPLY"
        return ["HOOK"] + middle + ["CLOSER"]
```

---

## Etapa 5 — Monólogo

### Density de palavras por duração de clip
```python
WORD_DENSITY = {
    # (min_duration, max_duration): (min_words, max_words)
    (4,  10):  (12, 20),
    (11, 12):  (20, 28),
    (13, 15):  (28, 35),
}

def words_for_duration(seconds):
    for (low, high), (min_w, max_w) in WORD_DENSITY.items():
        if low <= seconds <= high:
            return min_w, max_w
    return 28, 35  # default para clips de 15s
```

### Regras de escrita do monólogo

```
PRIMEIRA PALAVRA de qualquer board:
NUNCA começar com: OK / Okay / Alright / So / Yeah / Um / Well / Like / Wait / Hold on

Boards K > 1:
NUNCA começar com: hey / hi / olá / oi gente / hoje vou mostrar /
                   deixa eu te falar sobre / então esse produto /
                   "as I was saying" / "going back to"

NUNCA usar estas frases (AI giveaways):
- "I'm obsessed" / "estou obcecada"
- "you have to try this" / "você precisa disso"
- "game changer" / "mudou minha vida" (muito genérico)
- "ten out of ten" / "100%" como elogio
- "mind-blowing" / "unreal" / "out of this world"
- "Trust me on this"

USAR EM VEZ:
- Descrições sensoriais específicas ("dissolve completinho, não deixa rastro")
- Contexto temporal real ("depois de uns 20 dias", "depois de um mês")
- Comparações concretas ("de 2kg para 4kg")
- Situações do cotidiano ("sacolas do mercado", "fim do parque")
```

---

## Etapa 6 — Geração dos Boards

### Estrutura do prompt (imagegen_2_0)

```
[REFERÊNCIAS]
@Image1 = produto (ANGLE LOCK instrução)
@Image2 = personagem
@Image3 = board anterior (apenas K > 1)

[LAYOUT]
"A single horizontal storyboard sheet composed of exactly three equal-size 
9:16 vertical slots arranged in one row, separated by thin white gutters 
on a clean white background, total sheet aspect 16:9."

[CADA SLOT]
"Slot N — [FRAMING] [POV]: [ação] [alocação de mãos] [expressão] [produto]"

[RENDERING RULES — obrigatórias no final]
"No on-image text of any kind. No header, no captions, no numbers, 
no watermarks. No mirror shots. No deformed hands. No third arm.
Product at realistic real-world scale. Product placement clean."
```

### Framings disponíveis por arc role

```python
FRAMING_BY_ARC = {
    "FULL_ARC":    ["TIGHT CLOSE-UP", "MACRO ou TIGHT CLOSE-UP", "THREE-QUARTER ou FULL-BODY WIDE"],
    "HOOK":        ["TIGHT ou MEDIUM CLOSE-UP", "MEDIUM", "THREE-QUARTER ou FULL-BODY WIDE"],
    "HOOK+SETUP":  ["TIGHT CLOSE-UP", "MEDIUM", "MEDIUM CLOSE-UP"],
    "MAIN":        ["MEDIUM CLOSE-UP", "TIGHT ou MACRO", "THREE-QUARTER"],
    "REVEAL":      ["MEDIUM TRIPOD", "MACRO", "MEDIUM CLOSE-UP"],
    "APPLY":       ["MEDIUM TRIPOD", "MACRO", "MEDIUM ou THREE-QUARTER"],
    "APPLY+CLOSER":["MEDIUM-TIGHT", "MACRO", "THREE-QUARTER ou FULL-BODY WIDE"],
    "CLOSER":      ["TIGHT CLOSE-UP", "MEDIUM", "THREE-QUARTER ou FULL-BODY WIDE"],
}

# REGRA: os 3 framings DEVEM cobrir pelo menos 1 TIGHT, 1 MID, 1 WIDE
# Se todos os 3 forem "medium close-up" = reescrever
```

### Regra de POV e mãos — a mais importante

```
SELFIE POV:
- Uma mão segura o celular (fora do frame, ou forearm visível na borda)
- APENAS UMA mão disponível para ação
- NUNCA dois objetos na mão livre em selfie
- Celular NUNCA aparece no frame (a câmera É o celular)

TRIPOD POV:
- Ambas as mãos livres
- Celular não existe no frame
- Indicado para: abrir embalagem, misturar, aplicar produto em pele

REGRA DE DECISÃO:
- Ação requer 2 mãos → Tripod obrigatório
- Ação com 1 mão + falar → Selfie OK
- Ação com produto + outro objeto → Tripod
```

### Angle Lock do produto

```
Em todo prompt de board que tem produto:
"@Image1 is the product reference. ANGLE LOCK: the product shows only 
the visible front-facing side from @Image1. Do not rotate, spin, flip, 
or reveal unseen sides. The product label, color, shape, and logo are 
identical across all appearances."
```

### Escala realista do produto

```python
PRODUCT_SIZES = {
    "perfume_50ml":     "~10-12cm tall, fits comfortably in one palm",
    "perfume_100ml":    "~13-16cm tall",
    "serum_30ml":       "~8-10cm tall, fits in fingers",
    "cream_jar_50ml":   "~6-8cm wide, sits on palm",
    "tube_cream":       "12-18cm long",
    "lipstick":         "7-9cm tall",
    "pump_250ml":       "18-22cm tall, two-hand grip natural",
    "powder_tub_300g":  "~12cm tall, fits in one hand",
    "capsule_bottle":   "~8-10cm tall",
    "energy_drink":     "~12cm tall standard can",
}

# Incluir no prompt:
# "Product is rendered at realistic real-world scale relative to the 
# character's hand and body. The product is approximately [X cm] tall 
# and fits naturally in the character's hand without enlargement."
```

### Lotes de geração de boards

```python
def generate_boards_in_batches(n_boards, character_id, product_id, api):
    """
    Geração em lotes para maximizar velocidade mantendo continuidade.
    
    Estratégia:
    - Board 1: solo (necessário como âncora)
    - Boards 2-8: paralelo (referencia Board 1)
    - Boards 9-15: paralelo (referencia Board 8)
    - etc.
    
    NUNCA gerar todos em paralelo sem referência — quebra continuidade.
    """
    MAX_CONCURRENT_IMAGES = 8
    boards = {}
    
    # Board 1 solo
    boards[1] = generate_board(1, n_boards, character_id, product_id, 
                                prev_board_id=None, api=api)
    
    # Lotes subsequentes
    i = 2
    while i <= n_boards:
        batch_end = min(i + MAX_CONCURRENT_IMAGES - 1, n_boards)
        prev_board_id = boards[i - 1]  # sempre o último do lote anterior
        
        # Submeter lote em paralelo
        batch_jobs = {}
        for k in range(i, batch_end + 1):
            job_id = submit_board(k, n_boards, character_id, product_id,
                                  prev_board_id=prev_board_id, api=api)
            batch_jobs[k] = job_id
        
        # Aguardar todos do lote
        for k, job_id in batch_jobs.items():
            boards[k] = wait_for_job(job_id, api=api)
        
        i = batch_end + 1
    
    return boards
```

---

## Etapa 7 — Geração dos Clips Seedance 2.0

### Estrutura do prompt

```
Style & Mood: UGC iPhone aesthetic, [luz do board], 
[SELFIE: front-facing camera, intimate handheld feel | 
 TRIPOD: locked-off on tripod, completely static, frozen frame | 
 MIXED: starts SELFIE handheld, hard-cuts to TRIPOD locked-off, hard-cuts back to SELFIE],
social media vertical format.

Narrative Summary: [1 frase do arco do clip] performed by an INSANELY hyped creator 
with explosive screaming energy throughout.

Dynamic Description:
Cut 1 (0-Xs) — [FRAMING] [POV]: [ação + 5+ micro-beats + expressão + mãos]. Hard cut to.
Cut 2 (Xs-Ys) — [FRAMING] [POV]: [ação + 5+ micro-beats + expressão]. Hard cut to.
Cut 3 (Ys-end) — [FRAMING] [POV]: [ação + 5+ micro-beats + expressão].

Static Description: [cenário, materiais, luz — 1-2 frases]

Audio: She speaks to camera, iPhone microphone audio with natural room tone[, bracketed sounds se K=1]: "[monólogo]"

Facial features clear and undistorted, consistent clothing throughout.
Shot on iPhone, natural lighting, social media aesthetic,
[slight natural handheld micro-shake | locked-off frozen frame | 
 handheld micro-shake during selfie cuts, locked-off frozen frame during tripod cuts].
No on-screen text, no subtitles, no captions, no watermarks.
```

### Time-slicing padrão

```python
def timeslice_cuts(duration_seconds):
    """
    Distribui o clip em 3 cortes. Ligeiramente back-loaded (payoff no final).
    """
    slices = {
        4:  (1.5, 1.5, 1.0),
        6:  (2.0, 2.0, 2.0),
        10: (3.0, 3.5, 3.5),
        12: (3.5, 4.0, 4.5),
        15: (4.5, 5.0, 5.5),
    }
    return slices.get(duration_seconds, (duration_seconds/3,) * 3)
```

### Micro-beats — menu por registro de energia

```python
# DEFAULT: usar predominantemente do registro HYPED
HYPED_BEATS = [
    "WILD open-mouth scream-gasp (jaw dropped wide, eyes blown wide, neck tendons visible)",
    "mouth blown open in full scream of excitement",
    "dramatic head jerk back recoil with explosive joy",
    "eyebrows shoot skyward",
    "knuckles white grip-tighten on product",
    "mock-confused squint then break-into-laugh",
    "slow head shake with massive grin",
    "full-body satisfaction shudder",
    "eye-roll then explosive grin back to lens",
    "head thrown back with burst of laughter",
    "cheek puff out then deflate",
]

# CALM: usar apenas se brief indica goth / cinematic / clinical / luxury-passive
CALM_BEATS = [
    "weight shift", "hair touch", "glance break", "head tilt",
    "eyebrow flash", "hand gesture", "posture shift", "lip movement",
    "shoulder shrug", "breath inhale/exhale", "jaw set",
    "knuckle tightening", "lean forward/back", "micro-grin",
]

# REGRA: mínimo 5 micro-beats por corte, sem repetir a mesma combinação entre cortes
```

### Regas críticas do prompt de clip

```
TRIPOD cuts — PROIBIDO usar estas palavras:
handheld / shake / drift / wobble / sway / slight movement /
micro-shake / intimate handheld / natural movement / subtle movement

SELFIE cuts — PROIBIDO:
mirror selfie / looking at her phone / phone in her hand /
holding phone up to face / over-the-shoulder / phone screen visible /
reflection / mirror

NUNCA em qualquer corte:
"smiles at the camera" / "looks at the camera" /
"sits in front of the camera" / "holds the product and talks" /
expressão idêntica nos 3 cortes

PRODUTO — Uma instância apenas:
"exactly one bottle" / "single product instance" / 
nunca multiplicar o produto (Seedance tende a criar múltiplas cópias em contexto de "compras")
```

### Parâmetros da API

```python
CLIP_PARAMS = {
    "model": "seedance_2_0",
    "aspect_ratio": "9:16",
    "resolution": "1080p",
    "generate_audio": True,
    # duration: variável por clip (4-15s)
}
```

### Lotes de geração de clips

```python
MAX_CONCURRENT_VIDEOS = 8  # limite do plano Ultra

def generate_clips_in_batches(boards, monologue_segments, api):
    """
    Submete clips em lotes de MAX_CONCURRENT_VIDEOS.
    Enquanto um lote roda, baixa os clips do lote anterior.
    """
    all_clips = {}
    
    board_ids = list(boards.keys())
    
    for batch_start in range(0, len(board_ids), MAX_CONCURRENT_VIDEOS):
        batch = board_ids[batch_start:batch_start + MAX_CONCURRENT_VIDEOS]
        
        # Submeter lote
        jobs = {}
        for k in batch:
            job_id = submit_clip(
                board_id=boards[k],
                monologue=monologue_segments[k],
                api=api
            )
            jobs[k] = job_id
        
        # Aguardar e baixar
        for k, job_id in jobs.items():
            url = wait_for_job(job_id, api=api)
            download_clip(url, f"output/clip_{k}.mp4")
            all_clips[k] = f"output/clip_{k}.mp4"
    
    return all_clips
```

---

## Etapa 8 — Montagem Final

### Hard cut concat (lossless)

```bash
# Criar filelist na ordem correta
for i in $(seq 1 $N_CLIPS); do
  echo "file 'output/clip_${i}.mp4'" >> output/filelist.txt
done

# Concatenar sem re-encode
ffmpeg -y -f concat -safe 0 -i output/filelist.txt -c copy output/final.mp4
```

**Por que `-c copy` e não re-encode:**
- Preserva qualidade original (1080p, bitrate original)
- 100x mais rápido — segundos em vez de minutos
- Zero perda de qualidade
- Único caso em que re-encode é necessário: burn de legendas (vf subtitles)

### Geração do SRT

```python
def generate_srt(monologue_segments, clip_durations):
    """
    Gera arquivo SRT com timecodes precisos.
    Cada segmento de monólogo é dividido em ~2-3 linhas por corte.
    """
    srt_entries = []
    current_time = 0.0
    counter = 1
    
    for k, (segment, duration) in enumerate(zip(monologue_segments, clip_durations)):
        # Dividir segmento em chunks de ~8-10 palavras por linha
        words = segment.split()
        chunk_size = max(8, len(words) // 3)
        chunks = [words[i:i+chunk_size] for i in range(0, len(words), chunk_size)]
        
        time_per_chunk = duration / len(chunks)
        
        for chunk in chunks:
            start = current_time
            end = current_time + time_per_chunk
            text = " ".join(chunk)
            
            srt_entries.append(
                f"{counter}\n"
                f"{format_time(start)} --> {format_time(end)}\n"
                f"{text}\n"
            )
            counter += 1
            current_time = end
        
    return "\n".join(srt_entries)

def format_time(seconds):
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    ms = int((seconds % 1) * 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
```

### Burn de legendas (com re-encode)

```bash
# Estilo UGC padrão — fonte grande, branca, outline preto, centralizado embaixo
ffmpeg -y -i output/final.mp4 \
  -vf "subtitles=output/subs.srt:force_style='
    FontName=Arial,
    FontSize=22,
    PrimaryColour=&H00FFFFFF,
    OutlineColour=&H00000000,
    Outline=2,
    Shadow=1,
    Alignment=2,
    MarginV=40,
    Bold=1'" \
  -c:v libx264 -preset ultrafast -crf 23 \
  -c:a copy \
  output/final_subtitled.mp4
```

**Aviso de performance:** Burn de legendas em vídeo 1080p de 220s demora ~5-10 minutos em CPU comum. Para produção, usar GPU (`-c:v h264_nvenc` se disponível) ou entregar o `.srt` separado para o cliente importar no CapCut/Premiere.

---

## Regras Gerais de Negócio — Checklist Completo

### Produto
- [ ] ANGLE LOCK em todo prompt que menciona produto (só o lado frontal visível na referência)
- [ ] Escala real (~Xcm) explicitamente mencionada — câmera se aproxima, produto não cresce
- [ ] Produto sempre: totalmente visível na mão | totalmente escondido | ausente. NUNCA parcial
- [ ] Máximo 1 ação de produto por corte (abrir OU misturar OU beber — não os três)
- [ ] Tampa removida desaparece — nunca volta
- [ ] Apenas 1 instância do produto em cena — Seedance multiplica se não for explícito

### Personagem
- [ ] Variety Roll executado antes do prompt (8 inteiros via secrets.randbelow)
- [ ] Override do usuário sempre ganha sobre o roll
- [ ] Produto NUNCA está nas mãos do personagem na imagem de personagem (entra só no vídeo)
- [ ] Modéstia de outfit sempre explicitada
- [ ] `enhance_prompt: False` no Soul 2.0

### Boards
- [ ] 3 framings DIFERENTES por board: 1 tight + 1 mid + 1 wide
- [ ] POV cadence padrão FULL_ARC: SELFIE → TRIPOD → SELFIE
- [ ] Selfie POV: 1 mão ocupada, 1 livre — nunca 2 objetos em selfie
- [ ] Board K>1 sempre tem @Image3 = board anterior
- [ ] Sem texto sobreposto, sem headers, sem watermarks

### Clips
- [ ] Monólogo dividido por segmento — não o texto inteiro num clip de 15s
- [ ] Board 1 / K=1: pode ter sons entre colchetes no início do áudio
- [ ] Boards K>1: áudio começa mid-thought, sem "oi", "olá", "hoje vou mostrar"
- [ ] Primeira palavra nunca é OK/Okay/Alright/So/Yeah/Um/Well/Like
- [ ] "Hard cut to." entre Cut 1→2 e Cut 2→3 (literalmente essa string)
- [ ] Expressão diferente em cada um dos 3 cortes
- [ ] 5+ micro-beats por corte
- [ ] Palavras proibidas em cortes TRIPOD: handheld/shake/drift/wobble
- [ ] Palavras proibidas em cortes SELFIE: mirror/phone in hand/phone screen

### Montagem
- [ ] Clips baixados em ordem numérica (clip_1.mp4 → clip_N.mp4)
- [ ] Concatenação via `-c copy` (stream copy, sem re-encode)
- [ ] Hard cuts apenas — nunca fade/dissolve entre clips por padrão
- [ ] SRT gerado com timecodes precisos antes do burn

---

## Tratamento de Erros

### Seedance retorna `status: nsfw`
```python
def handle_nsfw_rejection(board_k, character_id, product_id, api):
    """
    NÃO retry com os mesmos inputs — vai falhar de novo.
    
    1. Regenerar o personagem com outfit mais conservador:
       navy button-down fully buttoned to collar +
       layered over cream camisole base +
       tucked into high-waisted dark trousers
    
    2. Regenerar o board K com o novo personagem
    
    3. Re-submeter o clip com o novo board
    
    4. Incluir descrição do outfit no quality suffix do prompt Seedance
    """
    safe_outfit = (
        "navy button-down shirt fully buttoned to the collar, "
        "layered over a fitted cream camisole base, "
        "tucked into high-waisted dark trousers"
    )
    new_character = regenerate_character(outfit_override=safe_outfit, api=api)
    new_board = regenerate_board(k=board_k, character_id=new_character, api=api)
    return submit_clip(board_id=new_board, api=api)
```

### imagegen_2_0 job timeout
```python
# Aguardar até 900s (15 min) antes de considerar falha
# Boards complexos com 3 referências podem demorar 2-3x mais
BOARD_TIMEOUT = 900  # segundos
CLIP_TIMEOUT = 900   # segundos
POLL_INTERVAL = 5    # segundos
```

### Rate limit (concurrent jobs)
```python
# Nunca submeter mais de MAX_CONCURRENT jobs ao mesmo tempo
# Aguardar todos do lote anterior terminarem antes de submeter o próximo
# Não usar delegate_task para fan-out — compartilham o mesmo limite de workspace
MAX_CONCURRENT_IMAGES = 8
MAX_CONCURRENT_VIDEOS = 8
```

---

## Inputs da Skill — Interface Mínima

```python
class UGCFlowInput:
    product_image_path: str          # caminho local ou URL da imagem do produto
    duration_seconds: int            # duração total desejada (ex: 30, 60, 120, 220)
    brief: str                       # descrição do testemunho (benefícios, angle, target)
    language: str = "pt-BR"         # idioma do monólogo
    person_photo_path: str = None    # opcional — se fornecido, usa como personagem
    persona_overrides: dict = None   # opcional — overrides do variety roll
    # ex: {"age_band": "65+", "hair_color": "white natural"}
```

---

## Outputs da Skill

```
output/
├── final.mp4              # vídeo concatenado sem legenda
├── final_subtitled.mp4    # vídeo com legenda queimada (se solicitado)
├── subs.srt               # arquivo de legendas
├── clip_1.mp4             # clips individuais (se o cliente quiser editar)
    ...
├── clip_N.mp4
├── boards/
│   ├── board_1.png        # boards storyboard (para referência/arquivo)
│   └── ...
└── documentation.md       # log de decisões e prompts
```

---

## Referências de Modelos

| Etapa | Modelo | Parâmetros fixos |
|---|---|---|
| Personagem | `text2image_soul_v2` | aspect_ratio: 3:4, quality: 1080p, enhance_prompt: false |
| Boards | `imagegen_2_0` | aspect_ratio: 16:9 |
| Clips | `seedance_2_0` | aspect_ratio: 9:16, resolution: 1080p, generate_audio: true |
| Montagem | ffmpeg | -c copy (sem re-encode) |
| Legendas | ffmpeg + SRT | -preset ultrafast -crf 23 (se burn necessário) |

---

*Documento de orientação — pipeline ugc-flow para Claude Code*  
*Baseado na execução real: DouraVita Creatina, 220s, 15 boards, maio 2026*

