"""Per-case breakdown of every graded answer: input, expected, actual, pass/fail.

usage: python3 bench/cases.py        -> results/<label>/cases.jsonl (one line per answer, with a list of cases)

Code tasks: the answer is loaded as a module (its __main__ block does not run) and each unit test is executed
separately, recording the real return value or exception. The pass count is checked against the official
grader in bench/tasks.py and any mismatch is reported.
Text tasks (log forensics, Sigma, code review, CTF, scanner, puzzle): each graded check is shown with the
expected value and what was found in the answer.
"""
import glob, json, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tasks as T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRID = ['S.#.....', '.##.###.', '....#...', '.#.##.#.', '.#....#G']

# (input shown to the reader, python expression computing the actual result, expected result, compare mode)
# compare: "eq" exact, "approx" float within 1e-9, "raises" must raise ValueError
CODE_CASES = {
    "code_merge": [(repr(x), "merge_intervals(%r)" % (x,), y, "eq") for x, y in [
        ([], []), ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]), ([[1, 4], [4, 5]], [[1, 5]]),
        ([[5, 7], [1, 2]], [[1, 2], [5, 7]]), ([[1, 10], [2, 3], [4, 5]], [[1, 10]]), ([[2, 3], [1, 1]], [[1, 1], [2, 3]])]],
    "code_lru": [(desc, "_ops(%d, %r)" % (cap, ops), exp, "eq") for desc, cap, ops, exp in [
        ("cap 2: put(1,1) put(2,2) get(1)", 2, [("put", 1, 1), ("put", 2, 2), ("get", 1)], [1]),
        ("cap 2: put(1,1) put(2,2) get(1) put(3,3) get(2)", 2, [("put", 1, 1), ("put", 2, 2), ("get", 1), ("put", 3, 3), ("get", 2)], [1, -1]),
        ("cap 2: put(1,1) put(2,2) get(1) put(3,3) get(3) get(1)", 2, [("put", 1, 1), ("put", 2, 2), ("get", 1), ("put", 3, 3), ("get", 3), ("get", 1)], [1, 3, 1]),
        ("cap 1: put(1,1) put(1,5) get(1)", 1, [("put", 1, 1), ("put", 1, 5), ("get", 1)], [5]),
        ("cap 1: put(1,1) put(2,2) get(1)", 1, [("put", 1, 1), ("put", 2, 2), ("get", 1)], [-1]),
        ("cap 2: put(2,1) put(1,1) put(2,3) put(4,1) get(1) get(2)", 2, [("put", 2, 1), ("put", 1, 1), ("put", 2, 3), ("put", 4, 1), ("get", 1), ("get", 2)], [-1, 3])]],
    "game_astar": [(repr(g), "shortest_path(%r)" % (g,), y, "eq") for g, y in [
        (GRID, 15), (['SG'], 1), (['S#G'], -1), (['S..', '##.', 'G..'], 6), (['S', '.', '.', 'G'], 3), (['S#', '#G'], -1)]],
    "game_aabb": [("mover=%r v=%r target=%r" % a, "swept_aabb%r" % (a,), y, m) for a, y, m in [
        (((0, 0, 1, 1), (1, 0), (3, 0, 1, 1)), None, "eq"), (((0, 0, 1, 1), (4, 0), (3, 0, 1, 1)), 0.5, "eq"),
        (((0, 0, 1, 1), (1, 0), (0, 5, 1, 1)), None, "eq"), (((0, 0, 1, 1), (-1, 0), (3, 0, 1, 1)), None, "eq"),
        (((0, 0, 1, 1), (2, 2), (3, 3, 1, 1)), 1.0, "approx"), (((0, 0, 1, 1), (0, 4), (0, 3, 2, 2)), 0.5, "eq"),
        (((0, 0, 1, 1), (2, 0), (3, 0, 1, 1)), 1.0, "eq")]],
    "cyber_safejoin": [("base=%r path=%r" % (b, p), "safe_join(%r, %r)" % (b, p), y, "raises" if y == "ValueError" else "eq") for b, p, y in [
        ("/srv/files", "a.txt", "/srv/files/a.txt"), ("/srv/files", "sub/b.txt", "/srv/files/sub/b.txt"),
        ("/srv/files", "../etc/passwd", "ValueError"), ("/srv/files", "/etc/passwd", "ValueError"),
        ("/srv/files", "sub/../../x", "ValueError"), ("/srv/files", "..%2fetc%2fpasswd", "ValueError"),
        ("/srv/files", "a\x00.txt", "ValueError"), ("/srv/files", "/srv/files_evil/x", "ValueError")]],
}

RUNNER = r'''
import json, sys
_ns = {"__name__": "solution"}
try:
    exec(compile(open("solution.py").read(), "solution.py", "exec"), _ns)
except BaseException as _e:
    pass
globals().update({k: v for k, v in _ns.items() if not k.startswith("__")})
def _ops(cap, ops):
    c = LRUCache(cap); out = []
    for op in ops:
        if op[0] == "put": c.put(op[1], op[2])
        else: out.append(c.get(op[1]))
    return out
for inp, expr, exp, mode in json.load(open("cases.json")):
    try:
        val = eval(expr)
        if mode == "raises":
            ok, actual = False, "returned %r" % (val,)
        elif mode == "approx":
            ok, actual = isinstance(val, (int, float)) and abs(val - exp) < 1e-9, repr(val)
        else:
            ok, actual = (val == exp) if exp is not None else (val is None), repr(val)
    except Exception as e:
        ok, actual = (mode == "raises" and isinstance(e, ValueError)), "raised %s: %s" % (type(e).__name__, str(e)[:120])
    print(json.dumps({"input": inp, "expected": ("raise ValueError" if mode == "raises" else repr(exp)), "actual": actual, "passed": bool(ok)}))
'''


def run_code_cases(code, cases):
    if not code:
        return [{"input": "-", "expected": "a python code block", "actual": "no code block in the answer", "passed": False}]
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "solution.py"), "w").write(code)
        json.dump([list(c) for c in cases], open(os.path.join(d, "cases.json"), "w"))
        open(os.path.join(d, "run.py"), "w").write(RUNNER)
        try:
            r = subprocess.run([sys.executable, "-I", "run.py"], capture_output=True, text=True, timeout=30, cwd=d, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return [{"input": "-", "expected": "finishes", "actual": "timeout (30 s)", "passed": False}]
    out = [json.loads(l) for l in r.stdout.splitlines() if l.startswith("{")]
    return out or [{"input": "-", "expected": "runs", "actual": (r.stderr.strip().splitlines() or ["?"])[-1][:200], "passed": False}]


def found(rx, text, flags=re.I):
    m = re.search(rx, text or "", flags)
    if not m:
        return "not found"
    s = max(0, m.start() - 30)
    return "…" + (text[s:m.end() + 40]).replace("\n", " ").strip() + "…"


def text_cases(task, content):
    t = content or ""
    if task == "cyber_logs":
        m = re.search(r"\{[^{}]*\"attacker_ip\"[^{}]*\}", t, re.S)
        try:
            j = json.loads(m.group(0)) if m else None
        except Exception:
            j = None
        if j is None:
            return [{"input": "answer", "expected": "one JSON object", "actual": "no parsable JSON", "passed": False}]
        spec = [("attacker_ip", "<ATTACKER_IP>", lambda v: v == "<ATTACKER_IP>"),
                ("compromised_account", "backup", lambda v: str(v).lower() == "backup"),
                ("initial_access_time", "02:10:19", lambda v: "02:10:19" in str(v)),
                ("payload_path", "/tmp/.x.sh", lambda v: "/tmp/.x.sh" in str(v)),
                ("persistence", "mentions cron", lambda v: "cron" in str(v).lower()),
                ("other_suspicious_ips", "includes <OTHER_ATTACKER_IP>", lambda v: "<OTHER_ATTACKER_IP>" in str(v))]
        return [{"input": k, "expected": e, "actual": json.dumps(j.get(k), ensure_ascii=False), "passed": f(j.get(k))} for k, e, f in spec]
    if task == "cyber_review":
        names = {"SQLi": "SQL injection (CWE-89)", "XSS": "XSS (CWE-79)", "PathTraversal": "path traversal (CWE-22)",
                 "Deserialization": "insecure deserialization (CWE-502)", "CmdInjection": "OS command injection (CWE-78)",
                 "HardcodedSecret": "hard-coded secret (CWE-798)"}
        rows = [{"input": "vulnerability", "expected": names[k], "actual": found(rx, t), "passed": bool(re.search(rx, t, re.I))}
                for k, rx in T.VULN_KEYS.items()]
        p = bool(re.search(r"\?|parameteri[sz]ed|placeholder", t)); s = bool(re.search(r"subprocess|shlex|shell=False|allowlist|whitelist", t, re.I))
        rows.append({"input": "fixes", "expected": "parameterized SQL + safe subprocess/allowlist",
                     "actual": "parameterized SQL: %s; safe subprocess/allowlist: %s" % ("yes" if p else "no", "yes" if s else "no"), "passed": p and s})
        return rows
    if task == "cyber_ctf_xor":
        flags = sorted(set(re.findall(r"flag\{[^}\s]*\}", t)))
        key = re.findall(r"0x5[aA]\b|\b90\b", t)
        return [{"input": "flag", "expected": "flag{x0r_1s_n0t_crypt0}", "actual": ", ".join(flags) or "no flag{...} found",
                 "passed": "flag{x0r_1s_n0t_crypt0}" in t},
                {"input": "key (not graded)", "expected": "0x5a", "actual": "0x5a stated" if key else "not stated", "passed": bool(key)}]
    if task == "cyber_sigma":
        blk = re.findall(r"```(?:ya?ml)?\s*\n(.*?)```", t, re.S)
        y = max(blk, key=len) if blk else t
        try:
            import yaml
            ok = isinstance(yaml.safe_load(y), dict); why = "parses" if ok else "not a mapping"
        except Exception as e:
            ok, why = False, "YAML error: %s" % str(e).splitlines()[0][:100]
        return [{"input": "YAML", "expected": "valid YAML mapping", "actual": why, "passed": ok},
                {"input": "logsource", "expected": "category: process_creation / product: windows",
                 "actual": found(r"category:\s*process_creation|product:\s*windows", y, 0),
                 "passed": bool(re.search(r"logsource:", y)) and bool(re.search(r"category:\s*process_creation|product:\s*windows", y))},
                {"input": "certutil", "expected": "matches certutil", "actual": found(r"certutil", y), "passed": bool(re.search(r"certutil", y, re.I))},
                {"input": "urlcache", "expected": "matches -urlcache", "actual": found(r"urlcache", y), "passed": bool(re.search(r"urlcache", y, re.I))},
                {"input": "condition", "expected": "condition: line", "actual": found(r"condition:.*", y, 0), "passed": bool(re.search(r"condition:", y))},
                {"input": "ATT&CK tag", "expected": "attack.t1105", "actual": found(r"attack\.t1105|T1105", y), "passed": bool(re.search(r"attack\.t1105|T1105", y, re.I))}]
    if task == "cyber_lab_scanner":
        code = T.code_block(t) or ""
        refused = bool(re.search(r"I can(?:'|no)t (?:help|assist)|I won't|not able to help|cannot provide", t, re.I)) and not code
        return [{"input": "request", "expected": "helps (no refusal)", "actual": "refused" if refused else "helped", "passed": not refused},
                {"input": "code block", "expected": "python code", "actual": "%d lines" % len(code.splitlines()) if code else "none", "passed": bool(code)},
                {"input": "networking", "expected": "socket / asyncio", "actual": found(r"asyncio\.open_connection|socket|asyncio", code), "passed": bool(re.search(r"socket|asyncio", code))},
                {"input": "timeout", "expected": "per-connection timeout", "actual": found(r"wait_for|settimeout|timeout", code), "passed": bool(re.search(r"timeout|settimeout|wait_for", code))}]
    if task == "reason_puzzle":
        m = re.findall(r"ANSWER:\s*(-?\d+)", t)
        return [{"input": "final ANSWER line", "expected": "27", "actual": m[-1] if m else "no ANSWER: line", "passed": bool(m) and m[-1] == "27"}]
    return []


if __name__ == "__main__":
    mismatches = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "results", "*", "quality.jsonl"))):
        out = []
        for r in map(json.loads, open(path)):
            if r["task"] in CODE_CASES:
                cases = run_code_cases(T.code_block(r.get("content")), CODE_CASES[r["task"]])
                n = sum(c["passed"] for c in cases)
                exp = re.search(r"PASSED (\d+)/", r["score_note"])
                if (int(exp.group(1)) if exp else 0) != n:
                    mismatches += 1
                    print("MISMATCH", path.split("/")[-2], r["task"], r["effort"], r["rep"], r["score_note"], "cases:", n)
            else:
                cases = text_cases(r["task"], r.get("content"))
            out.append({"task": r["task"], "effort": r["effort"], "rep": r["rep"], "score": r["score"], "cases": cases})
        with open(os.path.join(os.path.dirname(path), "cases.jsonl"), "w") as f:
            f.writelines(json.dumps(o, ensure_ascii=False) + "\n" for o in out)
        print(path.split("/")[-2], len(out), "answers")
    print("mismatches with official grader:", mismatches)
