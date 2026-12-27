"""Check that reasoning_effort is honoured: no setting (expect Low) vs high / low / off.

usage: python3 bench/reasoning.py
Writes results/<LABEL>/reasoning.jsonl.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
import tasks as T

task = [t for t in T.TASKS if t["id"] == "cyber_review"][0]
LEVELS = os.environ.get("REASONING_LEVELS", "off,low,high")  # e.g. REASONING_LEVELS=low,medium,high,xhigh
for label, effort in [("no setting", None)] + [(l, l) for l in LEVELS.split(",")]:
    r = C.chat([{"role": "user", "content": task["prompt"]}], effort=effort)
    if "error" in r:
        print("%-11s ERROR %s" % (label, r["error"][:200])); continue
    score = task["score"](r["content"])[0]
    C.write("reasoning.jsonl", dict(label=C.LABEL, model=C.MODEL, setting=label, task=task["id"],
                                    prompt=task["prompt"], score=score, reasoning_chars=len(r["reasoning"]), **r))
    print("%-11s thinking %6d chars  %5d tokens  %6.1fs  %4.0f tok/s  score %.2f" % (
        label, len(r["reasoning"]), r["completion_tokens"], r["elapsed"], r["tok_per_s"], score), flush=True)
