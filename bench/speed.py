"""Decode-speed test, same prompts as the original comparison.

code  : HTML5 platformer, 3000 max tokens, 2 runs
prose : ransomware IR playbook, 3000 max tokens, 2 runs
think : swept-AABB explanation + code, 3000 max tokens, 2 runs
conc3 : 3 requests at once (code/prose/code), 2000 max tokens, total tok/s
No reasoning_effort is sent, so the server default (Low) is measured.

usage: python3 bench/speed.py [--config "splash+dflash2"]
"""
import argparse, concurrent.futures as cf, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

PROMPTS = [
    ("code", "Write a complete single-file HTML5 canvas 2D platformer: player movement with acceleration, jumping with gravity, tile-map collisions, collectible coins, enemies that patrol, and a score HUD. Output only the code."),
    ("prose", "Write a detailed ransomware incident response playbook for a mid-size company's SOC: detection signals, triage, containment, eradication, recovery, evidence handling, and communication. Use headings and bullet points."),
    ("think", "For a 2D platformer, write Python function swept_aabb(mover, velocity, target) returning time of first contact in [0,1] or None, boxes (x,y,w,h). Explain briefly then give code."),
]

ap = argparse.ArgumentParser()
ap.add_argument("--config", default="")
a = ap.parse_args()

C.chat([{"role": "user", "content": "hi"}], max_tokens=8)  # warm-up / load
summary = {}
for name, prompt in PROMPTS:
    runs = [C.chat([{"role": "user", "content": prompt}], max_tokens=3000) for _ in range(2)]
    tok = sum(r["completion_tokens"] for r in runs)
    el = sum(r["elapsed"] for r in runs)
    summary[name] = round(tok / el)
    for i, r in enumerate(runs):
        C.write("speed.jsonl", dict(label=C.LABEL, model=C.MODEL, config=a.config, test=name, run=i, prompt=prompt, **r))
    print("%-6s %4d tok/s" % (name, summary[name]), flush=True)

conc_prompts = [PROMPTS[i % 2][1] for i in range(3)]
t = time.time()
with cf.ThreadPoolExecutor(3) as ex:
    runs = list(ex.map(lambda p: C.chat([{"role": "user", "content": p}], max_tokens=2000), conc_prompts))
el = time.time() - t
summary["conc3"] = round(sum(r["completion_tokens"] for r in runs) / el)
for i, (p, r) in enumerate(zip(conc_prompts, runs)):
    C.write("speed.jsonl", dict(label=C.LABEL, model=C.MODEL, config=a.config, test="conc3", run=i, prompt=p, **r))
print("conc3  %4d tok/s (total)" % summary["conc3"], flush=True)
C.write("speed_summary.jsonl", dict(label=C.LABEL, model=C.MODEL, config=a.config,
                                    time=time.strftime("%Y-%m-%d %H:%M"), **summary))
