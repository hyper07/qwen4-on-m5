"""Render results/<label>/*.jsonl as readable Markdown: results/<label>/transcripts/*.md

usage: python3 bench/transcripts.py
One file per test type; each entry shows the exact prompt, the request parameters, the model's thinking
(collapsed), the full answer and the score.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
FENCE = "`" * 4  # outputs contain ``` code blocks, so wrap them in four backticks


def rows(label, name):
    p = os.path.join(RES, label, name)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def params(r):
    q = r.get("request") or {}
    keys = ["max_tokens", "temperature", "top_p", "top_k", "reasoning_effort"]
    return ", ".join("%s=%s" % (k, q[k]) for k in keys if k in q) or "-"


def block(title, text):
    return ["**%s**" % title, "", FENCE + "text", (text or "(empty)").rstrip(), FENCE, ""]


def cases_md(cases):
    if not cases:
        return []
    esc = lambda x: str(x).replace("|", "\\|").replace("\n", " ").replace("\x00", "\\x00")[:160]
    out = ["**Test cases (%d/%d passed)**" % (sum(c["passed"] for c in cases), len(cases)), "",
           "| # | Input | Expected | Actual | Result |", "|---:|---|---|---|---|"]
    out += ["| %d | `%s` | `%s` | `%s` | %s |" % (i + 1, esc(c["input"]), esc(c["expected"]), esc(c["actual"]), "✅" if c["passed"] else "❌")
            for i, c in enumerate(cases)]
    return out + [""]


def entry(head, r, prompt_text, extra="", cases=None):
    out = ["### " + head, "", "%s tokens: %s · time: %ss · %s tok/s · finish: %s · params: %s%s" % (
        "", r.get("completion_tokens"), r.get("elapsed"), r.get("tok_per_s"), r.get("finish_reason"), params(r), extra), ""]
    out[2] = out[2].lstrip(" ")
    if r.get("error"):
        out += block("Error", r["error"])
    out += block("Input prompt", prompt_text)
    if r.get("reasoning"):
        out += ["<details><summary>Model thinking (%d chars)</summary>" % len(r["reasoning"]), "", FENCE + "text",
                r["reasoning"].rstrip(), FENCE, "", "</details>", ""]
    out += block("Output", r.get("content"))
    out += cases_md(cases)
    return out


def toc(entries):
    return ["| # | Entry |", "|---:|---|"] + ["| %d | [%s](#%s) |" % (i + 1, h, anchor(h)) for i, h in enumerate(entries)] + [""]


def anchor(h):
    return "".join(c for c in h.lower().replace(" ", "-") if c.isalnum() or c in "-_")


for label in sorted(d for d in os.listdir(RES) if os.path.isdir(os.path.join(RES, d))):
    od = os.path.join(RES, label, "transcripts")
    os.makedirs(od, exist_ok=True)
    index = ["# Transcripts: %s" % label, "", "Readable copies of the JSONL results in `results/%s/`." % label, ""]

    cmap = {(c["task"], c["effort"], c["rep"]): c["cases"] for c in rows(label, "cases.jsonl")}
    q = sorted(rows(label, "quality.jsonl"), key=lambda r: (["off", "low", "high"].index(r["effort"]) if r["effort"] in ("off", "low", "high") else 9, r["task"], r["rep"]))
    if q:
        heads, body = [], []
        for r in q:
            h = "%s effort=%s run=%d score=%.2f" % (r["task"], r["effort"], r["rep"], r["score"])
            heads.append(h)
            fix = (" · before grader fix: %.2f (%s)" % (r["score_before_fix"], r["score_note_before_fix"])) if "score_before_fix" in r else ""
            body += entry(h, r, r["prompt"], " · scorer: %s%s" % (r["score_note"], fix), cases=cmap.get((r["task"], r["effort"], r["rep"])))
        open(os.path.join(od, "quality.md"), "w").write("\n".join(
            ["# Quality transcripts: %s" % label, "", "%d graded answers (11 tasks × off/low/high × 2 runs). Scorers are in `bench/tasks.py`." % len(q), ""]
            + toc(heads) + body))
        index.append("- [quality.md](quality.md): %d graded answers, average score %.3f" % (len(q), sum(r["score"] for r in q) / len(q)))

    s = rows(label, "speed.jsonl")
    if s:
        heads, body = [], []
        for r in s:
            h = "%s run=%d (%s)" % (r["test"], r["run"], r.get("config", ""))
            heads.append(h)
            body += entry(h, r, r["prompt"])
        open(os.path.join(od, "speed.md"), "w").write("\n".join(["# Speed-test transcripts: %s" % label, ""] + toc(heads) + body))
        index.append("- [speed.md](speed.md): %d speed requests with full outputs" % len(s))

    rs = rows(label, "reasoning.jsonl")
    if rs:
        body = []
        for r in rs:
            body += entry("setting=%s score=%.2f thinking=%d chars" % (r["setting"], r["score"], r["reasoning_chars"]), r, r["prompt"])
        open(os.path.join(od, "reasoning.md"), "w").write("\n".join(["# Reasoning-effort transcripts: %s" % label, ""] + body))
        index.append("- [reasoning.md](reasoning.md): same task at no setting / high / low / off")

    v = rows(label, "vision.jsonl")
    if v:
        body = ["# Vision transcript: %s" % label, "", "Input image:", "", "![input](../vision_input.png)", ""]
        for r in v:
            body += entry("vision %s" % ("PASS" if r["passed"] else "FAIL"), r, r["prompt"] + "\n[image: vision_input.png]")
        open(os.path.join(od, "vision.md"), "w").write("\n".join(body))
        index.append("- [vision.md](vision.md): image + question + answer")

    lc = rows(label, "longctx.jsonl")
    if lc:
        body = ["# Long-context transcript: %s" % label, "",
                "The ~188K-token prompt is generated by `bench/longctx.py` (seed 1) and is not stored in full. "
                "It is 9000 lines like `Entry 0: <12 random words from a fixed list>.`, with one inserted line "
                "`Entry 6209-X: The vault access code for the blue datacenter is ORCHID-7731.`, followed by the question.", ""]
        for r in lc:
            body += entry("long context %s, %s prompt tokens" % ("PASS" if r["passed"] else "FAIL", r.get("prompt_tokens")), r,
                          r["request"]["messages"])
        open(os.path.join(od, "longctx.md"), "w").write("\n".join(body))
        index.append("- [longctx.md](longctx.md): long-context needle test")

    open(os.path.join(od, "README.md"), "w").write("\n".join(index) + "\n")
    print(label, "->", od)
