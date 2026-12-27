#!/bin/bash
# At login: wait for LM Studio's server, then make sure the default model is loaded on Splash + DFlash2.
MODEL="qwen4-35b-a3b-uncensored-oq4e-mtp"     # API identifier
CARD="local/qwen4-35b-a3b-uncensored-oq4e"    # local card: reasoning default Low, DFlash2 drafter, 200K context, 2 slots
LMS="$HOME/.lmstudio/bin/lms"
for i in $(seq 1 60); do
  curl -s -m 2 http://localhost:${PORT:-1234}/v1/models >/dev/null && break
  sleep 5
done
if "$LMS" ps 2>/dev/null | grep -q "^$MODEL "; then
  echo "$(date) $MODEL already loaded"; exit 0
fi
"$LMS" unload --all >/dev/null 2>&1      # 48 GB: only one 33 GB model fits
"$LMS" load "$CARD" --identifier "$MODEL" -y >/dev/null 2>&1 && echo "$(date) loaded $MODEL" || echo "$(date) FAILED to load $MODEL"
