#!/bin/bash
# Block credentials, IP addresses and private names from being committed to this public repo.
#
#   scripts/privacy-check.sh            # check staged changes (used by the pre-commit hook)
#   scripts/privacy-check.sh --all      # check every tracked file
#   scripts/privacy-check.sh --install  # install as .git/hooks/pre-commit
#
# Private names (customers, products, hostnames, usernames) go in a denylist OUTSIDE the repo, one per line:
#   ${PRIVACY_DENYLIST:-~/.config/qwen4-on-m5/denylist.txt}
# so the list itself is never published. 0.0.0.0 and 127.0.0.1 are allowed (bind-all / localhost).
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
DENY="${PRIVACY_DENYLIST:-$HOME/.config/qwen4-on-m5/denylist.txt}"
if [ "${1:-}" = "--install" ]; then
  printf '#!/bin/bash\nexec "%s/scripts/privacy-check.sh"\n' "$PWD" > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
  echo "installed .git/hooks/pre-commit"; [ -f "$DENY" ] || echo "note: no denylist at $DENY yet"; exit 0
fi
if [ "${1:-}" = "--all" ]; then FILES=$(git ls-files); else FILES=$(git diff --cached --name-only --diff-filter=ACM); fi
[ -z "$FILES" ] && exit 0
CRED='(sk-[A-Za-z0-9]{16,}|hf_[A-Za-z0-9]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[bap]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY|Bearer [A-Za-z0-9._-]{20,}|(api[_-]?key|secret|token|passw(or)?d)[A-Za-z_]*["'"'"' ]*[:=] *["'"'"'][A-Za-z0-9_./+=-]{12,}["'"'"'])'
IP='(^|[^0-9.])([0-9]{1,3}\.){3}[0-9]{1,3}([^0-9.]|$)'
hits=0
while IFS= read -r f; do
  [ -f "$f" ] || continue
  case "$f" in *.png|*.jpg|*.jpeg|*.gif|*.pdf|scripts/privacy-check.sh|bench/mask_ips.py) continue;; esac
  if [ "${1:-}" = "--all" ]; then src() { cat "$f"; }; else src() { git show ":$f"; }; fi
  m=$(src | grep -niE "$CRED" | grep -vE "os\\.environ|getenv|<[A-Z_]+>" | head -3); [ -n "$m" ] && { echo "CREDENTIAL? $f"; echo "$m" | cut -c1-120; hits=1; }
  m=$(src | grep -noE "$IP" | grep -vE '0\.0\.0\.0|127\.0\.0\.1' | head -3); [ -n "$m" ] && { echo "IP ADDRESS  $f: $(echo $m | tr '\n' ' ')"; hits=1; }
  if [ -f "$DENY" ]; then
    m=$(src | grep -niwF -f <(grep -vE '^\s*(#|$)' "$DENY") | head -3); [ -n "$m" ] && { echo "PRIVATE NAME $f"; echo "$m" | cut -c1-120; hits=1; }
  fi
done <<< "$FILES"
if [ "$hits" = 1 ]; then echo; echo "Blocked: remove or mask the items above (bench/mask_ips.py masks IPs)."; exit 1; fi
echo "privacy check: clean ($(echo "$FILES" | wc -l | tr -d ' ') files)"
