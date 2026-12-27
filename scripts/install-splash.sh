#!/bin/bash
# Install Qwen4-35B-A3B Uncensored on LM Studio with the Splash engine + RadixArk DFlash2 (Apple M3 or newer).
#
#   scripts/install-splash.sh [--model oq8e|oq4e] [--context N] [--parallel N] [--port N]
#                             [--bind 0.0.0.0] [--autostart] [--download] [--dry-run]
#
# Defaults are picked from this Mac's memory (see OPTIMAL_SETTINGS.md):
#   >= 96 GB : oQ8e, 1,000,000 context, 3 parallel
#   >= 48 GB : oQ4e,   200,000 context, 2 parallel
#   <  48 GB : not supported (the 35 GB model does not fit)
# Quit LM Studio before running: the script edits ~/.lmstudio/settings.json (a backup is kept) and reopens LM Studio.
# --dry-run prints every step without changing anything.
set -euo pipefail
cd "$(dirname "$0")/.."
REPO="$PWD"
LM="$HOME/.lmstudio"; LMS="$LM/bin/lms"

MODEL=""; CTX=""; PAR=""; PORT=1234; BIND=""; AUTOSTART=0; DOWNLOAD=0; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --model) MODEL="$2"; shift ;;  --context) CTX="$2"; shift ;;  --parallel) PAR="$2"; shift ;;
    --port) PORT="$2"; shift ;;    --bind) BIND="$2"; shift ;;
    --autostart) AUTOSTART=1 ;;    --download) DOWNLOAD=1 ;;      --dry-run) DRY=1 ;;
    -h|--help) sed -n '2,14p' "$0"; exit 0 ;;
    *) echo "unknown option $1"; exit 2 ;;
  esac; shift
done
run() { echo "+ $*"; [ "$DRY" = 1 ] || eval "$@"; }
say() { printf '\n== %s\n' "$*"; }

say "1. Check this Mac"
CHIP=$(sysctl -n machdep.cpu.brand_string); RAM_GB=$(( $(sysctl -n hw.memsize) / 1073741824 ))
echo "chip: $CHIP   memory: ${RAM_GB} GB   macOS: $(sw_vers -productVersion)"
if echo "$CHIP" | grep -qE 'Apple M[12]( |$)'; then
  echo "Upstream Splash needs an M3 or newer GPU. On M1/M2 use the splash-m1 port or LM Studio's oMLX + DFlash2 (INSTALL.md, part B)."; exit 1
fi
[ -x "$LMS" ] || { echo "LM Studio CLI not found at $LMS. Install LM Studio, open it once, then rerun."; exit 1; }
if [ -z "$MODEL" ]; then
  if [ "$RAM_GB" -ge 96 ]; then MODEL=oq8e; elif [ "$RAM_GB" -ge 48 ]; then MODEL=oq4e; else echo "Needs 48 GB or more."; exit 1; fi
fi
if [ "$MODEL" = oq8e ]; then
  HF_USER=bulletshimeji; HF_REPO=Qwen4-35B-A3B-Uncensored-oQ8e-mtp; CARD=qwen4-35b-a3b-uncensored; CFG=configs/oq8e-studio
  ID=qwen4-35b-a3b-uncensored-oq8e-mtp; : "${CTX:=1000000}"; : "${PAR:=3}"
else
  HF_USER=bulletshimeji; HF_REPO=Qwen4-35B-A3B-Uncensored-oQ4e-mtp; CARD=qwen4-35b-a3b-uncensored-oq4e; CFG=configs/oq4e
  ID=qwen4-35b-a3b-uncensored-oq4e-mtp; : "${CTX:=200000}"; : "${PAR:=2}"
fi
echo "plan: model $HF_USER/$HF_REPO · card local/$CARD · context $CTX · parallel $PAR · port $PORT"

say "2. Find (or download) the model and the DFlash2 draft"
find_model() { for root in "$LM/models" "$HOME/.cache/lm-studio/models"; do [ -d "$root/$1/$2" ] && { echo "$root/$1/$2"; return; }; done; }
for pair in "$HF_USER/$HF_REPO" "RadixArk/Qwen4-35B-A3B-Dflash2"; do
  dir=$(find_model "${pair%%/*}" "${pair##*/}")
  if [ -n "$dir" ]; then echo "found $pair at $dir"
  elif [ "$DOWNLOAD" = 1 ]; then run "\"$LMS\" get https://huggingface.co/$pair -y"
  else echo "MISSING $pair: download it in LM Studio (search '$pair') or rerun with --download"; [ "$DRY" = 1 ] || exit 1; fi
done

say "3. Install the Splash runtime"
if ls -d "$LM"/extensions/backends/splash-* >/dev/null 2>&1; then echo "Splash runtime already installed: $(ls -d "$LM"/extensions/backends/splash-* | xargs -n1 basename)"
else run "\"$LMS\" runtime get splash -y"; fi

say "4. Turn on the splashV2Engine flag (and the memory guard on 48-64 GB Macs)"
if pgrep -x "LM Studio" >/dev/null && [ "$DRY" = 0 ]; then
  echo "LM Studio is running. Quit it from the menu bar (LM Studio > Quit), then rerun this script."; exit 1
fi
run "cp \"$LM/settings.json\" \"$LM/settings.json.bak-\$(date +%Y%m%d-%H%M%S)\""
# Newer LM Studio keeps the flag under developer.experimentFlags; older builds read a top-level experimentFlags.
if plutil -extract developer xml1 -o /dev/null "$LM/settings.json" 2>/dev/null; then FLAGKEY=developer.experimentFlags; else FLAGKEY=experimentFlags; fi
run "plutil -replace $FLAGKEY -json '[\"splashV2Engine\"]' \"$LM/settings.json\""
if [ "$RAM_GB" -le 64 ]; then
  T=$(( (RAM_GB - 4) * 1073741824 ))
  run "plutil -replace modelLoadingGuardrails -json '{\"mode\":\"custom\",\"customThresholdBytes\":$T,\"alwaysAllowLoadAnyway\":false}' \"$LM/settings.json\""
fi

say "5. Install the model card (DFlash2 drafter, Reasoning Effort default Low, sampling) and load settings"
run "mkdir -p \"$LM/hub/models/local/$CARD\" \"$LM/.internal/user-concrete-model-default-config/local\""
run "cp \"$REPO/$CFG/model.yaml\" \"$REPO/$CFG/manifest.json\" \"$LM/hub/models/local/$CARD/\""
LOADCFG="$LM/.internal/user-concrete-model-default-config/local/$CARD.json"
if [ "$DRY" = 1 ]; then echo "+ write $LOADCFG (contextLength $CTX, numParallelSessions $PAR)"
else cat > "$LOADCFG" <<EOF
{
  "preset": "",
  "operation": { "fields": [] },
  "load": { "fields": [
    { "key": "llm.load.numParallelSessions", "value": $PAR },
    { "key": "llm.load.contextLength", "value": $CTX }
  ] }
}
EOF
echo "wrote $LOADCFG"; fi

say "6. Start LM Studio and its API server, then load the model"
run "open -a 'LM Studio'"
[ "$DRY" = 1 ] || sleep 15
run "\"$LMS\" server start --port $PORT ${BIND:+--bind $BIND}"
run "\"$LMS\" unload --all >/dev/null 2>&1 || true"
run "\"$LMS\" load local/$CARD --identifier $ID -y"

if [ "$AUTOSTART" = 1 ]; then
  say "7. Autostart at login (load model + keep the Mac awake)"
  run "mkdir -p \"$HOME/lm-splash\" \"$HOME/Library/LaunchAgents\""
  run "sed -e 's#^MODEL=.*#MODEL=\"$ID\"#' -e 's#^CARD=.*#CARD=\"local/$CARD\"#' -e 's#\${PORT:-1234}#$PORT#' \"$REPO/configs/launchagents/autoload.sh\" > \"$HOME/lm-splash/autoload.sh\" && chmod +x \"$HOME/lm-splash/autoload.sh\""
  run "sed 's#/Users/YOU#$HOME#g' \"$REPO/configs/launchagents/local.lm-autoload.plist\" > \"$HOME/Library/LaunchAgents/local.lm-autoload.plist\""
  run "cp \"$REPO/configs/launchagents/local.lm-keepawake.plist\" \"$HOME/Library/LaunchAgents/\""
  run "launchctl bootstrap gui/\$(id -u) \"$HOME/Library/LaunchAgents/local.lm-keepawake.plist\" 2>/dev/null || true"
  run "launchctl bootstrap gui/\$(id -u) \"$HOME/Library/LaunchAgents/local.lm-autoload.plist\" 2>/dev/null || true"
fi

say "Done. Check it with:"
echo "  BASE_URL=http://localhost:$PORT/v1 MODEL=$ID scripts/check.sh"
