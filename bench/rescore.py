"""Re-grade stored answers in results/*/quality.jsonl with the current scorers (no model calls).

usage: python3 bench/rescore.py
A changed row keeps its previous result in score_before_fix / score_note_before_fix.
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tasks as T

BY_ID = {t["id"]: t for t in T.TASKS}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for path in sorted(glob.glob(os.path.join(ROOT, "results", "*", "quality.jsonl"))):
    rows = [json.loads(l) for l in open(path)]
    changed = 0
    for r in rows:
        if r.get("error"):
            continue
        try:
            score, note = BY_ID[r["task"]]["score"](r["content"])
        except Exception as ex:
            score, note = 0.0, "scorer error: %s" % ex
        if score != r["score"]:
            r.setdefault("score_before_fix", r["score"])
            r.setdefault("score_note_before_fix", r["score_note"])
            print("%-16s %-5s %-16s rep%d  %.2f -> %.2f  (%s -> %s)" % (
                path.split("/")[-2], r["effort"], r["task"], r["rep"], r["score"], score, r["score_note"][:50], note))
            r["score"], r["score_note"] = score, note
            changed += 1
    with open(path, "w") as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    print("%s: %d rows re-graded" % (path.split("/")[-2], changed))
