#!/bin/bash
# Memory snapshot of one Mac running LM Studio. Run ON the Mac (locally or over ssh); prints one JSON line.
#   usage: bench/memstats.sh <label> <phase>      phase e.g. idle-loaded | under-load
# Apple Silicon has unified memory: "GPU memory" = system memory currently allocated / in use by the GPU (IOKit AGX counters).
# Plain shell only (no python), so it works on a fresh Mac without developer tools.
LABEL="${1:-unknown}"; PHASE="${2:-snapshot}"
GB() { awk -v b="$1" 'BEGIN{printf "%.2f", b/1073741824}'; }
PAGE=$(sysctl -n hw.pagesize)
RAM=$(sysctl -n hw.memsize)
vm() { vm_stat | awk -v k="$1" -F: '$1==k{gsub(/[ .]/,"",$2); print $2}'; }
ACTIVE=$(vm "Pages active"); WIRED=$(vm "Pages wired down"); COMP=$(vm "Pages occupied by compressor"); FREE=$(vm "Pages free")
USED=$(( (ACTIVE + WIRED + COMP) * PAGE ))
GPU_ALLOC=$(ioreg -r -d1 -c AGXAccelerator | grep -oE '"Alloc system memory"=[0-9]+' | head -1 | cut -d= -f2)
GPU_INUSE=$(ioreg -r -d1 -c AGXAccelerator | grep -oE '"In use system memory"=[0-9]+' | head -1 | cut -d= -f2)
WLIMIT=$(sysctl -n iogpu.wired_limit_mb 2>/dev/null)
SWAP_USED=$(sysctl -n vm.swapusage | awk '{for(i=1;i<=NF;i++) if($i=="used") {v=$(i+2); sub(/M/,"",v); print v}}')
FREEPCT=$(memory_pressure 2>/dev/null | awk -F': ' '/free percentage/{gsub(/%/,"",$2); print $2}')
SPLASH_RSS_KB=$(ps -axo rss,command | awk '/splash (serve|serve-native)|splash_engine/ && !/awk/ {s+=$1} END{print s+0}')
PC="$HOME/.lmstudio/.internal/prompt-cache"
PC_KB=$( [ -d "$PC" ] && du -sk "$PC" | cut -f1 || echo 0)
TMPC_KB=$(du -skc "${TMPDIR:-/tmp}"/splash-model-* 2>/dev/null | tail -1 | cut -f1); TMPC_KB=${TMPC_KB:-0}
LOADED=$("$HOME/.lmstudio/bin/lms" ps 2>/dev/null | awk 'NR>1 && NF>4 {for(i=1;i<=NF;i++) if($i=="GB") {print $1" "$(i-1)"GB ctx="$(i+1)" parallel="$(i+2); exit}}')
printf '{"label":"%s","phase":"%s","time":"%s","ram_total_gb":%s,"ram_used_gb":%s,"ram_free_pct":%s,"gpu_alloc_gb":%s,"gpu_in_use_gb":%s,"gpu_wired_limit_mb":"%s","splash_rss_gb":%s,"swap_used_gb":%s,"ssd_prompt_cache_gb":%s,"ssd_splash_tmp_gb":%s,"loaded":"%s"}\n' \
  "$LABEL" "$PHASE" "$(date '+%Y-%m-%d %H:%M:%S')" "$(GB $RAM)" "$(GB $USED)" "${FREEPCT:-null}" \
  "$(GB ${GPU_ALLOC:-0})" "$(GB ${GPU_INUSE:-0})" "${WLIMIT:-0} (0 = macOS default)" "$(GB $((SPLASH_RSS_KB*1024)))" \
  "$(awk -v m="${SWAP_USED:-0}" 'BEGIN{printf "%.2f", m/1024}')" "$(GB $((PC_KB*1024)))" "$(GB $((TMPC_KB*1024)))" "$LOADED"
