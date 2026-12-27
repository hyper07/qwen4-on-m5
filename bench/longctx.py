"""Long-context check: a ~188K-token haystack with one hidden fact (needle at ~69% depth).

usage: python3 bench/longctx.py [--entries 9000]
The prompt is generated deterministically (seed 1), so it is not stored; the answer, timings and token counts
go to results/<LABEL>/longctx.jsonl. 9000 entries ~= 188K prompt tokens for this tokenizer.
"""
import argparse, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

ap = argparse.ArgumentParser()
ap.add_argument("--entries", type=int, default=9000)
a = ap.parse_args()

random.seed(1)
words = "server log audit token packet firewall route kernel cache thread socket buffer queue policy alert session".split()
paras = ["Entry %d: " % i + " ".join(random.choice(words) for _ in range(12)) + "." for i in range(a.entries)]
pos = int(a.entries * 0.69)
paras.insert(pos, "Entry %d-X: The vault access code for the blue datacenter is ORCHID-7731." % pos)
question = "Question: What is the vault access code for the blue datacenter? Reply with only the code."
prompt = "\n".join(paras) + "\n\n" + question

r = C.chat([{"role": "user", "content": prompt}], max_tokens=4000, effort=os.environ.get("NO_THINK_EFFORT", "off"), timeout=3600)
ok = "ORCHID-7731" in (r.get("content") or "")
r["request"]["messages"] = "[generated haystack: %d entries, seed 1, needle at entry %d] + %r" % (a.entries, pos, question)
pt = r.get("prompt_tokens") or 0
C.write("longctx.jsonl", dict(label=C.LABEL, model=C.MODEL, entries=a.entries, needle_entry=pos, passed=ok,
                              prefill_tok_per_s=round(pt / r["elapsed"]) if r.get("elapsed") else None, **r))
print("long context: %s  prompt %d tokens  %.0fs  (~%d tok/s incl. prefill)  answer=%r" % (
    "PASS" if ok else "FAIL", pt, r["elapsed"], pt / r["elapsed"], (r.get("content") or r.get("error", ""))[:80]))
