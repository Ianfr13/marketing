#!/usr/bin/env bash
# Roda os 3 briefings smoke (Fase 2 migration plan UGC).
# Pré-requisitos: OPENROUTER_API_KEY, WAVESPEED_KEY, TMPUP_API_KEY (opt), ffmpeg.

set -euo pipefail

cd "$(dirname "$0")/../.."

export UGC_DYNAMIC_PROMPTS=true

briefings=(
  "briefings/example-cristina-creatina.yaml"
  "briefings/example-jose-creatina.yaml"
  "briefings/example-maria-omega.yaml"
)

for b in "${briefings[@]}"; do
  if [ ! -f "$b" ]; then
    echo "SKIP: $b não existe — pule ou crie antes de rodar smoke."
    continue
  fi
  slug=$(basename "$b" .yaml)
  echo "=== Smoke: $slug ==="
  python scripts/skill.py \
    --briefing "$b" \
    --state "./smoke_state_${slug}.json" \
    --output "./smoke_output_${slug}" \
    2>&1 | tee "./smoke_log_${slug}.txt"
done

echo "✓ all available briefings completed"
