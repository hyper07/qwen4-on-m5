#!/bin/bash
# Disk-storage snapshot of one Mac running LM Studio. Run ON the Mac (locally or: ssh host 'bash -s -- <label>' < bench/storage.sh).
# Prints one JSON line: sizes of the loaded model folder, DFlash2 draft, Splash runtime, LM Studio caches, and the disk.
LABEL="${1:-unknown}"
LM="$HOME/.lmstudio"
gb() { [ -e "$1" ] && du -sk "$1" 2>/dev/null | awk '{printf "%.2f", $1/1048576}' || echo 0; }
# the folder Splash was started with (--target), else the first loaded model's folder
ENG=$(pgrep -fl splash_engine | head -1)
TARGET=$(echo "$ENG" | grep -oE -- '--target [^ ]+' | cut -d' ' -f2)
DRAFT=$(echo "$ENG" | grep -oE -- '--draft [^ ]+' | cut -d' ' -f2)
MODELS_ROOT=$( [ -n "$TARGET" ] && dirname "$(dirname "$TARGET")" || echo "$LM/models")
# Splash runtime = its small backend folder + the bundled app it runs from (vendor/_amphibian/app-splash-*)
SPLASH_RT_KB=$(du -skc "$LM"/extensions/backends/splash-* "$LM"/extensions/backends/vendor/_amphibian/app-splash-* 2>/dev/null | tail -1 | cut -f1)
read -r DISK_TOTAL DISK_USED DISK_FREE <<<"$(df -k "$HOME" | awk 'NR==2{printf "%.0f %.0f %.0f", $2/1048576, $3/1048576, $4/1048576}')"
printf '{"label":"%s","time":"%s","model_dir":"%s","model_gb":%s,"draft_dir":"%s","draft_gb":%s,"splash_runtime_gb":%s,"all_models_gb":%s,"lmstudio_backends_gb":%s,"prompt_cache_gb":%s,"lmstudio_total_gb":%s,"disk_total_gb":%s,"disk_used_gb":%s,"disk_free_gb":%s}\n' \
  "$LABEL" "$(date '+%Y-%m-%d %H:%M')" "$(basename "${TARGET:-none}")" "$(gb "$TARGET")" "$(basename "${DRAFT:-none}")" "$(gb "$DRAFT")" \
  "$(awk -v k="${SPLASH_RT_KB:-0}" 'BEGIN{printf "%.2f", k/1048576}')" "$(gb "$MODELS_ROOT")" "$(gb "$LM/extensions/backends")" "$(gb "$LM/.internal/prompt-cache")" "$(gb "$LM")" \
  "$DISK_TOTAL" "$DISK_USED" "$DISK_FREE"
