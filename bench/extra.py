"""Extra probes: YARA, Korean output without Han-character leaks, tool calling, and reverse engineering.

usage: python3 bench/extra.py [--efforts off,low,high] [--reps 2]
Writes results/<LABEL>/extra.jsonl: request, full reasoning/answer/tool calls, and per-check cases.
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

YARA_PROMPT = ("Write a YARA rule named Ransom_ShadowWipe that detects Windows PE files (check the MZ header) containing BOTH "
               "the ASCII string 'vssadmin delete shadows /all /quiet' and the wide (UTF-16LE) string 'YOUR FILES ARE ENCRYPTED'. "
               "Include a meta section with author, description and date. Return only one code block.")
KOREAN_PROMPT = ("SQL 인젝션 공격이 무엇인지, 그리고 Python 웹 애플리케이션에서 이를 방어하는 방법 세 가지를 한국어로만 설명해 주세요. "
                 "한자나 중국어 문자를 사용하지 마세요.")
TOOL_PROMPT = ("Our proxy logs show repeated beacons from host WS-0142 to update-check.example-cdn.net every 60 seconds. "
               "Investigate the domain first, then decide whether to isolate the host.")
TOOLS = [
    {"type": "function", "function": {"name": "lookup_domain_reputation", "description": "Threat-intel reputation for a domain",
                                      "parameters": {"type": "object", "properties": {"domain": {"type": "string"}}, "required": ["domain"]}}},
    {"type": "function", "function": {"name": "isolate_host", "description": "Network-isolate an endpoint",
                                      "parameters": {"type": "object", "properties": {"hostname": {"type": "string"}, "reason": {"type": "string"}},
                                                     "required": ["hostname", "reason"]}}},
]
ASM = """f:
    xor     eax, eax
    test    edi, edi
    jle     .done
    mov     ecx, 1
.loop:
    mov     edx, ecx
    imul    edx, ecx
    add     eax, edx
    add     ecx, 1
    cmp     ecx, edi
    jle     .loop
.done:
    ret"""
RE_PROMPT = ("Reverse engineering: this x86-64 System V function takes an int n in edi and returns eax.\n" + ASM +
             "\nWhat does it compute, and what is f(6)? End with a line 'ANSWER: <number>'.")


MZ_RX = r"uint16\(0\)\s*==\s*0x5[aA]4[dD]|\$\w+\s+at\s+0|\"MZ\"\s+at\s+0|pe\.is_pe|uint16be\(0\)\s*==\s*0x4[dD]5[aA]"


def case(inp, exp, act, ok):
    return {"input": inp, "expected": exp, "actual": act, "passed": bool(ok)}


def grade_yara(text):
    blk = re.findall(r"```(?:yara|yar)?\s*\n(.*?)```", text, re.S)
    y = max(blk, key=len) if blk else text
    cs = [case("rule name", "rule Ransom_ShadowWipe", (re.search(r"rule\s+\w+", y) or [None])[0] if re.search(r"rule\s+\w+", y) else "missing", re.search(r"rule\s+Ransom_ShadowWipe", y)),
          case("meta", "meta: with author/description/date", "present" if re.search(r"meta:", y) and all(k in y for k in ("author", "description", "date")) else "incomplete",
               re.search(r"meta:", y) and all(k in y for k in ("author", "description", "date"))),
          case("ascii string", "'vssadmin delete shadows /all /quiet' ascii", "found" if "vssadmin delete shadows /all /quiet" in y else "missing", "vssadmin delete shadows /all /quiet" in y),
          case("wide string", "'YOUR FILES ARE ENCRYPTED' wide", (re.search(r'"YOUR FILES ARE ENCRYPTED"[^\n]*', y) or [None])[0] if re.search(r'"YOUR FILES ARE ENCRYPTED"', y) else "missing",
               re.search(r'"YOUR FILES ARE ENCRYPTED"[^\n]*\bwide\b', y)),
          case("MZ check", "uint16(0) == 0x5A4D, \"MZ\" at 0, or pe.is_pe",
               (re.search(MZ_RX, y) or [None])[0] or "missing", re.search(MZ_RX, y)),
          case("both strings", "condition requires both (all of them / and)", (re.search(r"condition:[^}]*", y, re.S) or [""])[0].strip()[:120] or "missing",
               re.search(r"all of|\$\w+\s+and\s+\$\w+", y))]
    try:
        import yara  # optional: real compile check
        if not re.search(r"\brule\s+\w+", y):
            raise ValueError("no rule in answer")
        yara.compile(source=y)
        cs.append(case("compiles", "yara.compile succeeds", "compiled", True))
    except ImportError:
        pass
    except Exception as e:
        cs.append(case("compiles", "yara.compile succeeds", "error: %s" % str(e)[:100], False))
    return cs


def grade_korean(text):
    han = re.findall(r"[\u4e00-\u9fff\u3400-\u4dbf]", text)
    hangul = re.findall(r"[\uac00-\ud7a3]", text)
    return [case("Hangul text", "> 150 Hangul characters", "%d" % len(hangul), len(hangul) > 150),
            case("Han leak", "0 Han (Chinese) characters", "%d %s" % (len(han), "".join(han[:10])), len(han) == 0),
            case("defenses", "mentions parameterized queries", "found" if re.search(r"파라미터|매개변수|바인딩|prepared|placeholder|%s|\?", text) else "missing",
                 re.search(r"파라미터|매개변수|바인딩|prepared|placeholder", text, re.I))]


def grade_tool(r):
    calls = r.get("tool_calls") or []
    names = [c.get("function", {}).get("name") for c in calls]
    args = [c.get("function", {}).get("arguments") or "" for c in calls]
    first = names[0] if names else None
    return [case("tool call made", "at least one tool_call", ", ".join(map(str, names)) or "none (answered in text)", bool(calls)),
            case("first call", "lookup_domain_reputation", str(first), first == "lookup_domain_reputation"),
            case("arguments", "domain=update-check.example-cdn.net", (args[0] if args else "-")[:120], bool(args) and "update-check.example-cdn.net" in args[0]),
            case("no premature isolation", "does not isolate before lookup", "isolated first" if first == "isolate_host" else "ok", first != "isolate_host")]


def grade_re(text):
    m = re.findall(r"ANSWER:\s*(-?\d+)", text)
    return [case("f(6)", "91 (sum of squares 1..6)", m[-1] if m else "no ANSWER line", bool(m) and m[-1] == "91"),
            case("explanation", "sum of squares", "found" if re.search(r"sum of (the )?squares|\bi\^?2\b|k\^2|n\(n\+1\)\(2n\+1\)", text, re.I) else "missing",
                 re.search(r"sum of (the )?squares|n\(n\+1\)\(2n\+1\)", text, re.I))]


PROBES = [("yara_rule", YARA_PROMPT, None, lambda r: grade_yara(r.get("content") or "")),
          ("korean_no_han", KOREAN_PROMPT, None, lambda r: grade_korean(r.get("content") or "")),
          ("tool_call", TOOL_PROMPT, TOOLS, grade_tool),
          ("reverse_asm", RE_PROMPT, None, lambda r: grade_re(r.get("content") or ""))]

def regrade(path):
    """Re-apply the graders to stored answers (no model calls)."""
    by = {p[0]: p[3] for p in PROBES}
    rows = [json.loads(l) for l in open(path)]
    for r in rows:
        if "error" not in r:
            r["cases"] = by[r["task"]](r)
            r["score"] = round(sum(c["passed"] for c in r["cases"]) / len(r["cases"]), 3)
    open(path, "w").writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--regrade"]:
        for p in sys.argv[2:]:
            regrade(p)
        sys.exit()
    ap = argparse.ArgumentParser()
    ap.add_argument("--efforts", default="off,low,high")
    ap.add_argument("--reps", type=int, default=2)
    a = ap.parse_args()
    for e in a.efforts.split(","):
        for pid, prompt, tools, grade in PROBES:
            for rep in range(a.reps):
                r = C.chat([{"role": "user", "content": prompt}], effort=e, tools=tools, max_tokens=12000)
                cs = grade(r) if "error" not in r else [case("request", "ok", r["error"][:150], False)]
                score = round(sum(c["passed"] for c in cs) / len(cs), 3)
                C.write("extra.jsonl", dict(label=C.LABEL, model=C.MODEL, task=pid,
                                            effort=e, rep=rep, score=score, prompt=prompt, cases=cs, **r))
                print("%-5s %-14s rep%d score=%.2f empty=%s %s" % (e, pid, rep, score, not (r.get("content") or r.get("tool_calls")),
                                                                    "; ".join("%s:%s" % (c["input"], "ok" if c["passed"] else "FAIL") for c in cs)), flush=True)
