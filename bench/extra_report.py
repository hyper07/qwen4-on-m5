"""Pages for the extra probes (YARA, Korean, tool calling, reverse engineering): results/extra/

usage: python3 bench/extra_report.py
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("BASE_URL", "x"); os.environ.setdefault("MODEL", "x"); os.environ.setdefault("LABEL", "_report")
import extra as X

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
OUT = os.path.join(RES, "extra")
os.makedirs(OUT, exist_ok=True)
F = "`" * 4
RUNS = [("studio-m5-ultra", "Mac Studio M5 Ultra · Uncensored oQ8e")]
INFO = {"yara_rule": ("YARA rule for a ransomware sample", "Rule name, meta, ASCII + wide strings, MZ check, condition needing both strings, and a real `yara.compile`."),
        "korean_no_han": ("Korean answer without Chinese characters", "More than 150 Hangul characters, zero Han (Chinese) characters, and mentions parameterized queries. "
                         ),
        "tool_call": ("Tool calling (SOC triage)", "Calls `lookup_domain_reputation` first with the right domain and does not isolate the host before checking."),
        "reverse_asm": ("Reverse engineering x86-64", "Identifies sum of squares and answers f(6) = 91.")}


def load(label):
    p = os.path.join(RES, label, "extra.jsonl")
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def esc(x):
    return str(x).replace("|", "\\|").replace("\n", " ")[:160]


data = {lab: load(lab) for lab, _ in RUNS}
avg = lambda v: "%.2f" % (sum(r["score"] for r in v) / len(v)) if v else "-"
ov = ["# Extra probes: YARA, Korean, tool calling, reverse engineering", "",
      "Run on the Mac Studio M5 Ultra (LM Studio Splash 1.9.3 + DFlash2), 2 runs per effort level. "
      "Sampling: temperature 0.6, top_p 0.95, top_k 20.", "",
      "| Probe | " + " | ".join("%s<br>off / low / high" % n for _, n in RUNS) + " |", "|---|" + "---|" * len(RUNS)]
for pid, _, _, _ in X.PROBES:
    ov.append("| [%s](%s.md) | %s |" % (INFO[pid][0], pid, " | ".join(
        " / ".join(avg([r for r in data[lab] if r["task"] == pid and r["effort"] == e]) for e in ["off", "low", "high"]) for lab, _ in RUNS)))
ov += ["| **All probes** | " + " | ".join("**%s**" % " / ".join(avg([r for r in data[lab] if r["effort"] == e]) for e in ["off", "low", "high"]) for lab, _ in RUNS) + " |",
       "| Empty answers (no text, no tool call) | " + " | ".join(" / ".join(str(sum(1 for r in data[lab] if r["effort"] == e and not (r.get("content") or r.get("tool_calls")))) for e in ["off", "low", "high"]) for lab, _ in RUNS) + " |", ""]
open(os.path.join(OUT, "README.md"), "w").write("\n".join(ov) + "\n")

for pid, prompt, tools, _ in X.PROBES:
    pg = ["# %s" % INFO[pid][0], "", "[← all probes](README.md)", "", "**Graded on:** " + INFO[pid][1], "",
          "## Input prompt", "", F + "text", prompt, F, ""]
    if tools:
        pg += ["Tools offered:", "", "```json", json.dumps(tools, indent=2), "```", ""]
    for lab, name in RUNS:
        rows = sorted([r for r in data[lab] if r["task"] == pid], key=lambda r: (["low", "high", "off"].index(r["effort"]), r["rep"]))
        if not rows:
            continue
        pg += ["## %s" % name, ""]
        for i, r in enumerate(rows):
            head = "effort %s · run %d · **score %.2f** · %s tokens · %ss" % (r["effort"], r["rep"], r["score"], r.get("completion_tokens"), r.get("elapsed"))
            body = []
            if r.get("reasoning"):
                body += ["<details><summary>Model thinking (%d chars)</summary>" % len(r["reasoning"]), "", F + "text", r["reasoning"].rstrip(), F, "", "</details>", ""]
            body += ["Output:", "", F + "markdown", (r.get("content") or "(empty)").rstrip(), F, ""]
            if r.get("tool_calls"):
                body += ["Tool calls:", "", "```json", json.dumps(r["tool_calls"], indent=2, ensure_ascii=False), "```", ""]
            body += ["| # | Check | Expected | Actual | Result |", "|---:|---|---|---|---|"]
            body += ["| %d | %s | `%s` | `%s` | %s |" % (j + 1, esc(c["input"]), esc(c["expected"]), esc(c["actual"]), "✅" if c["passed"] else "❌") for j, c in enumerate(r["cases"])]
            body.append("")
            pg += (["#### " + head, ""] + body) if i == 0 else (["<details><summary>%s</summary>" % head, ""] + body + ["</details>", ""])
    open(os.path.join(OUT, pid + ".md"), "w").write("\n".join(pg) + "\n")
print("\n".join(ov))
