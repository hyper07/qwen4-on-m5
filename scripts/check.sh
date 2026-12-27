#!/bin/bash
# Quick health check of an installed server (about 1 minute). Run on the Mac itself for the engine checks;
# the API checks also work against a remote server.
#
#   BASE_URL=http://localhost:1234/v1 MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp scripts/check.sh
#
# Checks: API reachable · model listed · Splash engine with the DFlash2 draft (local only) · reasoning effort
# none vs high actually changes the thinking · a short answer and its speed.
: "${BASE_URL:?set BASE_URL, e.g. http://localhost:1234/v1}" "${MODEL:?set MODEL (see GET /v1/models)}"
pass=0; fail=0
ok()  { echo "PASS  $*"; pass=$((pass+1)); }
bad() { echo "FAIL  $*"; fail=$((fail+1)); }
H=(-H "Content-Type: application/json"); [ -n "${API_KEY:-}" ] && H+=(-H "Authorization: Bearer $API_KEY")

curl -sf -m 5 "${H[@]}" "$BASE_URL/models" >/tmp/.qcheck_models 2>/dev/null && ok "API reachable at $BASE_URL" || { bad "API not reachable at $BASE_URL"; exit 1; }
grep -q "\"$MODEL\"" /tmp/.qcheck_models && ok "model $MODEL is listed" || bad "model $MODEL not in /v1/models"

case "$BASE_URL" in
  *localhost*|*127.0.0.1*)
    ENG=$(pgrep -fl splash_engine | head -1)
    [ -n "$ENG" ] && ok "Splash engine running" || bad "Splash engine not running (check the splashV2Engine flag, restart LM Studio)"
    echo "$ENG" | grep -q -- '--draft .*Dflash2' && ok "DFlash2 draft attached ($(basename "$(echo "$ENG" | grep -oE -- '--draft [^ ]+' | cut -d' ' -f2)"))" \
      || bad "no DFlash2 draft on the Splash engine (check the model card's drafters entry)"
    ;;
  *) echo "skip  engine checks (remote server)";;
esac

ask() {  # $1 effort, $2 prompt, $3 max_tokens -> prints "thinking_chars tokens seconds content" (plain shell + plutil, no python)
  local body t0 t1 out f; body=$(printf '{"model":"%s","messages":[{"role":"user","content":"%s"}],"max_tokens":%s,"reasoning_effort":"%s"}' "$MODEL" "$2" "$3" "$1")
  t0=$(date +%s); out=$(curl -s -m 600 "${H[@]}" "$BASE_URL/chat/completions" -d "$body"); t1=$(date +%s)
  f=$(mktemp); printf '%s' "$out" > "$f"
  local content think tok
  content=$(plutil -extract choices.0.message.content raw -o - "$f" 2>/dev/null) || { rm -f "$f"; echo ERR; return; }
  think=$(plutil -extract choices.0.message.reasoning_content raw -o - "$f" 2>/dev/null || true)
  tok=$(plutil -extract usage.completion_tokens raw -o - "$f" 2>/dev/null || echo 0); rm -f "$f"
  printf '%s %s %s %s\n' "$(printf '%s' "$think" | wc -m | tr -d ' ')" "$tok" "$((t1-t0))" "$(printf '%s' "$content" | tr '\n' ' ' | cut -c1-70)"
}
Q="Is 391 a prime number? If not, give its factors. Answer in one short sentence."
read -r n_think n_tok n_s n_txt <<<"$(ask none "$Q" 4000)"
read -r h_think h_tok h_s h_txt <<<"$(ask high "$Q" 16000)"
[ "$n_think" != ERR ] && ok "answer (effort none): ${n_txt} [${n_tok} tokens, ${n_s}s]" || bad "chat request failed"
if [ "$n_think" != ERR ] && [ "$h_think" != ERR ] && [ "${h_think:-0}" -gt "${n_think:-0}" ]; then
  ok "reasoning effort honoured: none ${n_think} vs high ${h_think} thinking chars"
else bad "reasoning effort not honoured (none ${n_think:-?}, high ${h_think:-?}); install the model card from configs/"; fi

echo; echo "$pass passed, $fail failed"; [ "$fail" = 0 ]
