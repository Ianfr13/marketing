# README — Pipeline UGC no Claude Code

## O que é isso

Pipeline de geração de vídeo UGC (talking-head review) via Claude Code.
Gera um vídeo vertical 9:16 de uma "criadora" revisando um produto,
do zero até o arquivo `.mp4` final com legendas.

## O que o pipeline produz

- Personagem gerada por IA (ou usa foto fornecida)
- N boards storyboard (1 por clip de 15s)
- N clips de vídeo Seedance 2.0 com áudio sincronizado
- Vídeo final concatenado
- Arquivo `.srt` de legendas em português

## Estrutura de arquivos

```
ugc-pipeline/
├── skill.py                        ← PONTO DE ENTRADA
├── config.py                       ← variáveis de ambiente
├── state.py                        ← persistência entre etapas
├── api/
│   ├── higgsfield.py               ← chamadas reais à API
│   └── mock.py                     ← modo de teste sem créditos
├── steps/
│   ├── product.py                  ← análise do produto
│   ├── character.py                ← prompt do personagem + variety roll
│   ├── monologue.py                ← escrita do monólogo
│   ├── boards.py                   ← prompts dos boards
│   ├── clips.py                    ← prompts dos clips Seedance
│   └── montage.py                  ← ffmpeg + srt
├── references/
│   ├── character.md                ← regras do personagem (calibrar)
│   ├── boards.md                   ← regras dos boards (calibrar)
│   └── clip_prompt.md              ← regras dos clips (calibrar)
├── logs/
│   ├── calibracao_personagem/      ← logs de calibração
│   ├── calibracao_boards/
│   └── calibracao_clips/
├── output/                         ← gerado automaticamente
│   ├── clip_1.mp4 ... clip_N.mp4
│   ├── final.mp4
│   └── subs.srt
├── .env                            ← suas chaves (não commitar)
├── .env.example                    ← template de variáveis
├── requirements.txt
└── README.md
```

## Configuração inicial (primeira vez)

### 1. Clonar e instalar dependências

```bash
git clone <seu-repo>
cd ugc-pipeline
pip install -r requirements.txt
```

### 2. Instalar ffmpeg

```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Verificar
ffmpeg -version
```

### 3. Configurar variáveis de ambiente

```bash
cp .env.example .env
# Editar .env com sua HIGGSFIELD_API_KEY
```

### 4. Testar sem gastar créditos

```bash
MOCK_MODE=true python skill.py \
  --product examples/produto_exemplo.jpg \
  --duration 30 \
  --brief "mulher falando sobre creatina para menopausa" \
  --target "mulher 65 anos menopausa"
```

Saída esperada:
```
⚠️  MOCK MODE ATIVO — nenhum crédito será consumido

 Pipeline: 2 boards × [15, 15] segundos
 Arc roles: ['HOOK+SETUP', 'APPLY+CLOSER']

[ 1/9 ] Verificando saldo...
        Saldo: 99999 créditos
[ 2/9 ] Fazendo upload do produto...
        Produto: [MOCK] abc12345...
...
==================================================
✓ Pipeline concluído!
  Vídeo final: ./output/final.mp4
  Duração: 30s
  Clips gerados: 2
  ⚠️  MOCK MODE — nenhum crédito foi consumido
==================================================
```

### 5. Primeira geração real

```bash
python skill.py \
  --product /caminho/para/produto.jpg \
  --duration 30 \
  --brief "mulher 65 anos, menopausa, testou creatina e teve resultado" \
  --target "mulher 65 anos, menopausa, sedentária tentando ser mais ativa"
```

## Uso avançado

### Usar foto de pessoa como personagem

```bash
python skill.py \
  --product produto.jpg \
  --person pessoa.jpg \     # ← skip geração de personagem
  --duration 60 \
  --brief "..."
```

### Retomar pipeline interrompido

```bash
# O pipeline salva estado automaticamente após cada etapa
# Se interrompido, basta rodar com --resume

python skill.py --resume --state ./pipeline_state.json
```

### Vídeo longo (220 segundos)

```bash
python skill.py \
  --product produto.jpg \
  --duration 220 \
  --brief "..." \
  --target "..."
# Gera 15 boards + 15 clips + montagem
# Tempo estimado: 20-30 minutos
# Custo estimado: ~270 créditos
```

## Calibração — por onde começar

Antes de usar em produção, calibre os três arquivos de referência.
A ordem é importante — cada fase depende da anterior.

### Fase 1: Personagem (30 gerações)

```bash
# Gerar só o personagem, variar o prompt sistematicamente
# Ver: docs/calibracao_personagem.md para o protocolo completo

MOCK_MODE=false python skill.py \
  --product produto.jpg \
  --duration 4 \          # clip curto = barato
  --brief "teste personagem" \
  --only-character         # flag para parar após etapa 3
```

Registrar cada resultado em `logs/calibracao_personagem/log_YYYYMMDD_sessao_1.md`

### Fase 2: Boards (50 gerações)

Após personagem calibrada, calibrar os boards.

```bash
python skill.py \
  --product produto.jpg \
  --duration 15 \          # 1 board
  --brief "..." \
  --only-boards
```

### Fase 3: Clips (100 gerações)

```bash
python skill.py \
  --product produto.jpg \
  --duration 6 \           # clip curto = barato para calibrar
  --brief "..."
```

### Critério de conclusão

Ver `docs/template_log_calibracao.md` para os critérios de graduação
de cada fase.

## Troubleshooting

### "HIGGSFIELD_API_KEY não definida"
```bash
# Verificar se o .env existe e tem a chave
cat .env | grep HIGGSFIELD

# Ou exportar diretamente
export HIGGSFIELD_API_KEY=hf_sua_chave
```

### "ffmpeg: command not found"
```bash
brew install ffmpeg   # macOS
apt install ffmpeg    # Linux
```

### "Job timeout após 900s"
O job provavelmente está travado. Verificar no dashboard da Higgsfield.
Rodar com `--resume` depois que o job completar no dashboard.

### "NSFW detectado"
O pipeline tenta recovery automaticamente (3 tentativas).
Se falhar nas 3, revisar o outfit e as poses nos arquivos de referência.
Ver `docs/processo_nsfw.md` para o processo completo.

### "Clip corrompido na montagem"
```bash
# Verificar qual clip está com problema
for i in $(seq 1 $N); do
  ffprobe -v quiet output/clip_$i.mp4 && echo "clip_$i OK" || echo "clip_$i PROBLEMA"
done
```

### O pipeline parou no meio — como retomar
```bash
# O estado é salvo automaticamente
# Basta rodar com --resume

python skill.py --resume
```

## Estimativa de custos

| Configuração | Boards | Clips | Custo estimado |
|---|---|---|---|
| 15s (1 board) | 1 | 1 | ~20 créditos |
| 30s (2 boards) | 2 | 2 | ~40 créditos |
| 60s (4 boards) | 4 | 4 | ~80 créditos |
| 120s (8 boards) | 8 | 8 | ~160 créditos |
| 220s (15 boards) | 15 | 15 | ~270 créditos |

*Inclui personagem, boards e clips. Não inclui retries de NSFW.*
*Calibração: ~5 créditos por geração de teste (clip de 6s)*

## Arquivos de documentação

| Arquivo | O que cobre |
|---|---|
| `docs/calibracao_personagem.md` | Como calibrar o personagem |
| `docs/calibracao_boards.md` | Como calibrar os boards |
| `docs/calibracao_clips.md` | Como calibrar os clips |
| `docs/template_log_calibracao.md` | Template para registrar experimentos |
| `docs/processo_escrita_monologo.md` | Como escrever o monólogo |
| `docs/processo_nsfw.md` | Como lidar com rejeições NSFW |
| `docs/orquestrador_skill_py.md` | Como o skill.py funciona |
| `docs/gaps_tecnicos_producao.md` | Problemas técnicos de produção |
| `docs/guia_arquivos_referencia.md` | Como construir os arquivos de referência |
| `docs/tomada_de_decisao.md` | Por que cada decisão foi tomada |

---

*Pipeline UGC — baseado no pipeline executado em produção (DouraVita Creatina, 220s, maio 2026)*

