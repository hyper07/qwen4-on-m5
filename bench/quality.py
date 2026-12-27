"""Quality suite: 11 scored tasks (code, game logic, cyber security, reasoning).

usage: python3 bench/quality.py [--efforts off,low,high] [--reps 2] [--conc 2]
Every request and full response (reasoning + answer) is written to results/<LABEL>/quality.jsonl.
"""
import argparse, concurrent.futures as cf, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C
import tasks as T

ap = argparse.ArgumentParser()
ap.add_argument("--efforts", default="off,low,high")
ap.add_argument("--reps", type=int, default=2)
ap.add_argument("--conc", type=int, default=2)
ap.add_argument("--tasks", default="")
a = ap.parse_args()

sel = [t for t in T.TASKS if not a.tasks or t["id"] in a.tasks.split(",")]
jobs = [(e, t, r) for e in a.efforts.split(",") for t in sel for r in range(a.reps)]


def work(job):
    effort, task, rep = job
    res = C.chat([{"role": "user", "content": task["prompt"]}], effort=effort)
    if "error" in res:
        score, note = 0.0, "ERR " + res["error"]
    else:
        try:
            score, note = task["score"](res["content"])
        except Exception as ex:  # scorer failure counts as 0
            score, note = 0.0, "scorer error: %s" % ex
    rec = dict(label=C.LABEL, model=C.MODEL, task=task["id"], category=task["cat"], effort=effort, rep=rep,
               score=score, score_note=note, prompt=task["prompt"], **res)
    C.write("quality.jsonl", rec)
    print("%-6s %-18s rep%d score=%.2f tok=%-6s %6.1fs %5s tok/s %s" % (
        effort, task["id"], rep, score, res.get("completion_tokens"), res["elapsed"], res.get("tok_per_s"), note[:60]),
        flush=True)


with cf.ThreadPoolExecutor(a.conc) as ex:
    list(ex.map(work, jobs))
