#!/bin/bash
# Run the full validation against one LM Studio server.
#
#   BASE_URL=http://<host>:<port>/v1 MODEL=<model-id> LABEL=<results-folder> [API_KEY=...] \
#     ./validate.sh [config-name] [all|speed|quality|reasoning|vision|longctx]
#
# Example (Mac Studio, run on the Studio itself):
#   BASE_URL=http://localhost:1234/v1 MODEL=qwen4-35b-a3b-uncensored-oq8e-mtp \
#     LABEL=studio-m5-ultra ./validate.sh "splash+dflash2"
#
# Results (every prompt and full output) go to results/$LABEL/*.jsonl; then run
#   python3 bench/summarize.py   to rebuild results/SUMMARY.md
set -euo pipefail
PY="${PY:-python3}"   # needs PyYAML for the Sigma-rule task: pip install pyyaml
cd "$(dirname "$0")"
: "${BASE_URL:?set BASE_URL}" "${MODEL:?set MODEL}" "${LABEL:?set LABEL}"
CONFIG="${1:-}"; WHAT="${2:-all}"
echo "== $LABEL  model=$MODEL  config=$CONFIG"
curl -sf "$BASE_URL/models" >/dev/null || { echo "server not reachable at $BASE_URL"; exit 1; }
case "$WHAT" in all|vision)    "$PY" bench/vision.py ;; esac
case "$WHAT" in all|reasoning) "$PY" bench/reasoning.py ;; esac
case "$WHAT" in all|speed)     "$PY" bench/speed.py --config "$CONFIG" ;; esac
case "$WHAT" in all|longctx)   "$PY" bench/longctx.py ;; esac
case "$WHAT" in all|quality)   "$PY" bench/quality.py --efforts off,low,high --reps 2 --conc 2 ;; esac
