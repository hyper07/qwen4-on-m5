# Detailed results

Every measurement behind the summary in [README.md](README.md). Raw data (every prompt and full model output) is in
[results/](results/); generated tables in [results/SUMMARY.md](results/SUMMARY.md). The M2 Max has its own page: [M2-MAX.md](M2-MAX.md).

## Results in detail

### Speed (tokens/s, default reasoning Low)

| Machine | Engine | Code | Prose | With thinking | 3 parallel (total) |
|---|---|---:|---:|---:|---:|
| Mac Studio M5 Ultra | **Splash + DFlash2** | **398** | **200** | **319** | **455** |
| M5 Max 128GB | **Splash + DFlash2** | **347** | **182** | **265** | **410** |
| M5 Pro 48 GB | **Splash + DFlash2, 200K context (current)** | **209** | **101** | **155** | **191** |
| M5 Pro 48 GB | Splash + DFlash2, 64K context | 212 | 113 | 167 | 201 |
| M5 Pro 48 GB | LM Studio MLX + MTP depth 2 (stock) | 107 | 91 | 103 | 108 |
| Mac Studio M2 Max | **splash-m1 1.9.2-m1 + DFlash2, 200K context, 2 parallel** | **157** | **83** | **126** | **169** |
| Mac Studio M2 Max | LM Studio oMLX + DFlash2 + model card, 200K context, 2 parallel | 110 | 75 | 96 | 100 ³ |
| Mac Studio M2 Max ² | splash-m1 1.9.2-m1 + DFlash2, 200K context, 2 parallel | **163–164** | **83** | **111–116** | **173** |
| Mac Studio M2 Max ² | LM Studio oMLX + DFlash2, 200K context, 2 parallel | 105–109 | 82–90 | 92 | 106 ³ |
| Mac Studio M2 Max ² | LM Studio oMLX + DFlash2, 400K context, 4 parallel | 100–104 | 78 | 93 | 118 |
| Mac Studio M2 Max ² | LM Studio oMLX + MTP | 91 | 78 | 83 | 113 |

² Earlier M2 Max runs, measured with a different script from the rows above (see the [M2 Max section](M2-MAX.md)): code and prose at reasoning `none`, thinking at `high`. Compare M2 Max rows with each other, not with the M5 rows.
³ With 2 parallel slots the third request waits for a free slot, so the 3-parallel total is lower than with 4 slots. One or two requests run at the same speed.

The M5 Max 128GB was re-run on AC power at 348 / 184 / 251 / 327, while Energy Mode was still Automatic and a Chrome tab and a video call were using the machine; the row above is the clean run.

Splash + DFlash2 is about **2× faster than LM Studio's stock MLX + MTP** on the same machine.
On the M2 Max, with the same scripts as the M5 Macs, the `splash-m1` port + DFlash2 is about **1.4× faster than LM Studio's oMLX + DFlash2 + model card** on code (157 vs 110), 1.3× on thinking, 1.1× on prose and 1.7× with 3 requests at once. It also uses about 10 GB less GPU memory.
Earlier runs (2026-12-26) showed the same gap on the bigger Macs. Mac Studio: MTP 225 / 164 / 197 / 304 → Splash 378 / 196 / 317 / 456.
M5 Max 128GB: MTP 132 / 112 / 153 / 215 → Splash 375 / 201 / 290 / 388.

### Quality (11 scored tasks × 2 runs per effort level)

| Machine | Off | Low | High |
|---|---:|---:|---:|
| Mac Studio (oQ8e) | 0.92 | 0.96 | 0.97 |
| M5 Max 128GB (oQ4e) | 0.88 | 1.00 | 1.00 |
| M5 Pro 48 GB (oQ4e) | 0.95 | 1.00 | 1.00 |
| Mac Studio M2 Max, splash-m1 (oQ4e) | 0.95 | 0.97 | 0.95 |
| Mac Studio M2 Max, LM Studio + model card (oQ4e) | 0.95 | 0.92 | 0.99 |

The M2 Max's failed answers are listed in [M2-MAX.md](M2-MAX.md#quality-22-graded-answers-per-cell).

The tasks cover Python coding, game logic (A*, swept AABB), cyber security (code review, auth-log
forensics, XOR CTF, Sigma rule, path-traversal-safe `safe_join`, an authorized port scanner) and a word puzzle.
Remaining misses:
- With reasoning off, an LRU cache or swept-AABB solution sometimes fails its unit tests.
- With reasoning off, the XOR CTF flag is occasionally miscopied after a correct decode.
- On the Studio, one A* answer at high and one LRU answer at low failed tests.
- On the Studio, one Sigma rule at low looped (repeated one list line until the 16,000-token cap) and was not valid YAML. It was the only one of 222 graded answers that did not end normally.

**Grader fix (2026-12-27):** six `safe_join` answers first scored 0. Each ended with its own `if __name__ == "__main__":` self-check, and the grader ran the answer as the main script. The demo called `safe_join` on an attack path, the function correctly raised `ValueError`, and the process stopped before any test ran. The grader now loads the answer as a module (`bench/tasks.py: run_tests`). `bench/rescore.py` re-graded the stored answers with no new model calls: all six pass 8/8, and no other score changed. The previous scores are kept in each row as `score_before_fix`.

With 22 answers per cell, one miss moves a score by about 0.05, so the gaps between machines are within noise.
Every answer below 1.0 is listed in [results/SUMMARY.md](results/SUMMARY.md).

### Long context (187,961-token prompt, one hidden fact, `bench/longctx.py`)

| Machine | Context | Answer | Time | Prompt tokens/s |
|---|---:|---|---:|---:|
| Mac Studio M5 Ultra | 1M | ORCHID-7731 ✓ | 17 s | 10,858 |
| M5 Max 128GB | 200K | ORCHID-7731 ✓ | 33 s | 5,620 |
| M5 Pro 48 GB | 200K | ORCHID-7731 ✓ | 58 s | 3,223 |
| Mac Studio M2 Max, splash-m1 | 200K | ORCHID-7731 ✓ | 186 s | 1,013 |
| Mac Studio M2 Max, LM Studio oMLX (no card), new text | 200K | ORCHID-7731 ✓ | 311 s | 605 |
| Mac Studio M2 Max, LM Studio oMLX | 200K | ORCHID-7731 ✓ | 85 s ⁷ | 2,218 ⁷ |

⁷ Probably helped by oMLX's prompt cache from an earlier 100K-token run with the same start; a cold oMLX run read about 635 tokens/s. Details in the [M2 Max section](M2-MAX.md).

On the M5 Pro, RAM peaked around 34.7 GB of 48 (42% free) during the long prompt, with no new swap.

Reasoning effort is honoured on all three machines (cyber_review task, thinking characters):
none 0 · low 1.8–6.7K · high 17–23K. Every level scored 1.00 on that task. Vision passed on all three.

### VRAM (GPU memory) usage

Apple Silicon has no separate VRAM card: the GPU uses the same unified memory as the CPU. "VRAM" here is the unified memory the
GPU has allocated and is using, read from macOS's GPU driver counters (`bench/memstats.sh`).

| Machine (model, context) | VRAM in use, idle | VRAM in use, under load | Peak VRAM allocated | GPU memory limit | Total memory |
|---|---:|---:|---:|---|---:|
| Mac Studio M5 Ultra (oQ8e 62 GB, 1M) | 38.4–43.0 GB | 44.3 GB (3 requests at once) | 45.9 GB | 86 GB (raised to 88,064 MB) | 96 GB |
| M5 Max 128GB (oQ4e 35 GB, 200K) | 28.0–30.5 GB | 28.4 GB (3 requests at once) | 40.3 GB | macOS default | 128 GB |
| M5 Pro 48 GB (oQ4e 35 GB, 200K) | 23.0–25.7 GB | 24.6 GB (188K-token prompt) | 27.0 GB | macOS default | 48 GB |
| Mac Studio M2 Max 64 GB, splash-m1 (oQ4e, 200K) | 24.3 GB | 26.8 GB (2 at once) | 29.5 GB (188K prompt) | 51.8 GB (macOS default) | 64 GB |
| Mac Studio M2 Max 64 GB, LM Studio oMLX (oQ4e, 200K) | 35.3 GB | 37.6 GB (2 at once) | 45.5 GB (188K prompt) | 51.8 GB (macOS default) | 64 GB |

- VRAM barely moves under load (at most about +1.5 GB on the M5 Macs, +2.5 GB on the M2 Max), because Splash's KV cache for the conversation is small even at 1M context.
- On the M2 Max, splash-m1 keeps the model's 11 GB per-layer embedding table on the SSD, so it holds about 11 GB less VRAM than oMLX.
- VRAM in use is lower than the model size: the weights are memory-mapped from disk, so macOS counts part of them as file cache
  rather than GPU allocations. Total RAM use is in the next table.
- The 35 GB oQ4e model runs inside macOS's default GPU memory limit on the 48 GB M5 Pro, so no `sysctl iogpu.wired_limit_mb` change is needed.

### Memory: GPU (unified), system RAM, SSD

Apple Silicon has no separate VRAM. "GPU" below is unified memory the GPU has allocated (IOKit counters).

| Machine | Phase | RAM used / total | VRAM (GPU) in use | Swap (SSD) | SSD prompt cache |
|---|---|---:|---:|---:|---:|
| Mac Studio | under load | 69.0 / 96 GB | 44.3 GB | 0.13 GB | 47.7 GB ¹ |
| M5 Max 128GB | under load | 92.6 / 128 GB ² | 28.4 GB | 0.98 GB | 1.7 GB ¹ |
| M5 Pro 48 GB | Splash, idle | 38.1 / 48 GB | 26.4 GB | 0 GB | 0 GB |
| M5 Pro 48 GB | Splash, under load | 36.4 / 48 GB | 22.6 GB | 0 GB | 0 GB |
| M5 Pro 48 GB | Splash 200K, 188K-token prompt | 34.7 / 48 GB | 24.6 GB | 1.13 GB ³ | 1.0 GB ³ |
| M5 Pro 48 GB | stock MLX + MTP | 41.5 / 48 GB | 34.3 GB | 1.19 GB | 1.0 GB |

¹ `~/.lmstudio/.internal/prompt-cache` is written by LM Studio's oMLX engine (left over from earlier MTP/DFlash tests).
Splash keeps its KV cache in RAM and writes nothing to SSD. It is safe to delete when not using oMLX.
² Whole machine, including other apps.
³ Left over from the stock-engine baseline run just before; not written by Splash.

On the 48 GB Mac, Splash leaves about 36% of RAM free and does not swap. The stock MLX engine leaves 21% free and swaps.
The 35 GB oQ4e model fits under macOS's default GPU memory limit, so no `sysctl` change is needed.

### Storage and RAM usage (snapshot 2026-12-27 12:32, model loaded and idle)

**Disk storage**

| Machine | Model folder | DFlash2 draft | Splash engine | **Needed to run** | All models on disk | LM Studio prompt cache | Disk free / total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mac Studio M5 Ultra | 57.8 GB (oQ8e) | 0.74 GB | 0.44 GB | **59.0 GB** | 152.0 GB ⁴ | 47.7 GB ⁵ | 895 / 1,858 GB |
| M5 Max 128GB | 32.9 GB (oQ4e) | 0.75 GB | 1.73 GB | **35.4 GB** | 66.4 GB ⁴ | 1.7 GB ⁵ | 651 / 1,858 GB |
| M5 Pro 48 GB | 32.9 GB (oQ4e) | 0.75 GB | 0.44 GB | **34.1 GB** | 33.6 GB | 1.0 GB ⁵ | 832 / 926 GB |

⁴ Includes other models kept on that Mac (for example the stock Qwen4 oQ8e/oQ4e builds); only the model folder, draft and engine are needed.
⁵ Written by LM Studio's oMLX engine during earlier MTP/DFlash tests. Splash does not use it, so it can be deleted.

**RAM (unified memory)**

| Machine | RAM used / total | Free | VRAM (GPU) in use | Splash process | Swap (SSD) |
|---|---:|---:|---:|---:|---:|
| Mac Studio M5 Ultra (oQ8e, 1M context) | 54.8 / 96 GB | 54% | 38.4 GB | 3.2 GB | 0.13 GB |
| M5 Max 128GB (oQ4e, 200K) | 92.8 / 128 GB ⁶ | 53% | 30.5 GB | 5.5 GB | 0.98 GB |
| M5 Pro 48 GB (oQ4e, 200K) | 36.9 / 48 GB | 38% | 25.7 GB | 2.1 GB | 0.61 GB |

⁶ Whole machine, including other apps that were open (Chrome, a video call). Under load (3 requests at once or a 188K-token prompt)
RAM rose by at most about 2.3 GB on any Mac (Mac Studio: 66.7 → 69.0 GB), because Splash's KV cache is small; see the memory table above and `results/<mac>/memory.jsonl`.

To measure on any Mac: `bench/storage.sh <label>` (disk) and `bench/memstats.sh <label> <phase>` (RAM), locally or piped over ssh.

## Reproduce / validate

Requirements: Python 3 with PyYAML (`pip install pyyaml`, used by the Sigma-rule scorer) and a running LM Studio server.

```bash
git clone https://github.com/hyper07/qwen4-on-m5 && cd qwen4-on-m5

# full run: vision, reasoning levels, speed, quality (66 graded answers)
BASE_URL=http://<host>:<port>/v1 \
MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp \
LABEL=my-mac \
./validate.sh "LM Studio Splash 1.9.3 + DFlash2"

# one part only: speed | quality | reasoning | vision
BASE_URL=... MODEL=... LABEL=... ./validate.sh "config name" speed

# memory snapshot (run ON the Mac, or pipe over ssh)
bench/memstats.sh my-mac idle-loaded >> results/my-mac/memory.jsonl
ssh user@host 'bash -s -- my-mac under-load' < bench/memstats.sh >> results/my-mac/memory.jsonl

# extra probes: YARA, Korean (no Han leak), tool calling, reverse engineering
BASE_URL=... MODEL=... LABEL=... python3 bench/extra.py

# long-context needle test (~188K tokens)
BASE_URL=... MODEL=... LABEL=... python3 bench/longctx.py

# rebuild results/SUMMARY.md and the readable transcripts
python3 bench/cases.py && python3 bench/summarize.py && python3 bench/transcripts.py && python3 bench/cyber_report.py && python3 bench/extra_report.py && python3 bench/mask_ips.py
```

Commands used for this report:

```bash
BASE_URL=http://<studio>:<port>/v1  MODEL=qwen4-35b-a3b-uncensored-oq8e-mtp LABEL=studio-m5-ultra ./validate.sh "LM Studio Splash 1.9.3 + DFlash2"
BASE_URL=http://<m5max>:<port>/v1 MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp LABEL=m5-max-128gb    ./validate.sh "LM Studio Splash 1.9.3 + DFlash2"
BASE_URL=http://<m5pro>:<port>/v1   MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp LABEL=m5-pro-48gb     ./validate.sh "LM Studio Splash 1.9.3 + DFlash2"
# stock-engine baseline on the M5 Pro (loaded with: lms load qwen4-35b-a3b-uncensored-oq4e-mtp --identifier mtp-baseline \
#   -c 65536 --parallel 2 --speculative-draft-mtp --speculative-draft-max-tokens 2)
BASE_URL=http://<m5pro>:<port>/v1   MODEL=mtp-baseline LABEL=m5-pro-48gb ./validate.sh "baseline: LM Studio MLX (oMLX) + MTP depth 2" speed
```

### Extra probes: YARA, Korean, tool calling, reverse engineering

[results/extra/](results/extra/README.md) holds four more probes on the Mac Studio (Uncensored oQ8e, 2 runs per effort), with full
inputs, outputs and per-check results (`bench/extra.py`):

| Probe | off / low / high |
|---|---|
| YARA rule (checked with a real `yara.compile`) | 0.93 / 0.93 / 1.00 |
| Korean answer with no Chinese characters | 0.67 / 0.83 / 0.67 |
| Tool calling (SOC triage) | 1.00 / 1.00 / 1.00 |
| Reverse engineering x86-64 | 1.00 / 1.00 / 1.00 |

Korean output is the weak spot: 5 of 6 answers contained Chinese words mixed into the Korean (e.g. 映射, 拼接, 想一想).

**Reverse engineering in detail.** The probe gives a short x86-64 System V function (a loop that does `imul edx, ecx` /
`add eax, edx`) and asks what it computes and what f(6) is. The answer is the sum of squares, 1² + … + 6² = **91**.

| Reasoning | Run 1 | Run 2 | Tokens | Time |
|---|---|---|---:|---:|
| Off | ✅ 91 | ✅ 91 | 314–345 | 0.8 s |
| Low | ✅ 91 | ✅ 91 | 323–406 | 0.8–1.3 s |
| High | ✅ 91 | ✅ 91 | 477–506 | 1.3–1.4 s |

Every answer traced the assembly instruction by instruction and named it a sum of squares. Even at High the model thought for
only about 400 characters. This is one short, unobfuscated function, so it shows reliable basic assembly reading. It does not
measure real reverse-engineering work such as stripped binaries, obfuscation, decompiler output or long functions.
**Actual input** (sent exactly like this; same prompt at every reasoning level):

````text
Reverse engineering: this x86-64 System V function takes an int n in edi and returns eax.
f:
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
    ret
What does it compute, and what is f(6)? End with a line 'ANSWER: <number>'.
````

**Actual output: reasoning off, run 1 · 314 tokens · 0.8 s · score 1.00**

Answer:

````markdown
# Reverse Engineering the x86-64 Function

## Tracing the Logic

Let me trace through this function step by step:

1. `xor eax, eax` — initializes `eax = 0` (accumulator)
2. `test edi, edi` / `jle .done` — if `n <= 0`, return 0
3. `mov ecx, 1` — sets `ecx = 1` (loop counter `i`)
4. **Loop body:**
   - `mov edx, ecx` — `edx = i`
   - `imul edx, ecx` — `edx = i * i` (i²)
   - `add eax, edx` — `eax += i²`
   - `add ecx, 1` — `i++`
   - `cmp ecx, edi` / `jle .loop` — continue while `i <= n`

So the loop computes: **f(n) = 1² + 2² + 3² + ... + n²**

This is the **sum of squares** from 1 to n.

## Computing f(6)

f(6) = 1² + 2² + 3² + 4² + 5² + 6²
     = 1 + 4 + 9 + 16 + 25 + 36
     = 91

ANSWER: 91
````

| Check | Expected | Actual | Result |
|---|---|---|---|
| f(6) | 91 (sum of squares 1..6) | 91 | ✅ |
| explanation | sum of squares | found | ✅ |

<details><summary>Actual output: reasoning low, run 1 · 406 tokens · 1.3 s · score 1.00</summary>

Model thinking (202 chars):

````text
We need sum of squares 1..n for n>=1, 0 for n<=0. f(6)=1+4+9+16+25+36=91.

Check loop: ecx=1, edx=1, eax=1, ecx=2, cmp 2<=6 loop... continues until ecx=7, 7<=6 false, exit. So sum squares 1..n. f(6)=91.
````

Answer:

````markdown
## Analysis

**Register roles:**
- `edi` = `n` (argument)
- `eax` = accumulator (zeroed at entry)
- `ecx` = loop counter `i`, starting at 1
- `edx` = scratch, holds `i*i`

**Control flow:**

```
eax = 0
if (n <= 0) return 0          ; test/jle guard
for (i = 1; i <= n; i++)      ; cmp ecx, edi ; jle → inclusive upper bound
    eax += i*i                ; imul edx,ecx ; add eax,edx
return eax
```

The guard means non‑positive `n` yields 0 (which is also what the closed form would give for `n = 0`).

**Closed form:**

$$f(n)=\sum_{i=1}^{n} i^2 = \frac{n(n+1)(2n+1)}{6}\quad (n\ge 1),\qquad f(n)=0 \text{ for } n\le 0$$

**Evaluating f(6):**

$1 + 4 + 9 + 16 + 25 + 36 = 91$

Cross-check with the formula: $\frac{6\cdot 7\cdot 13}{6} = 91$. ✓

ANSWER: 91
````

| Check | Expected | Actual | Result |
|---|---|---|---|
| f(6) | 91 (sum of squares 1..6) | 91 | ✅ |
| explanation | sum of squares | found | ✅ |

</details>

<details><summary>Actual output: reasoning high, run 1 · 477 tokens · 1.3 s · score 1.00</summary>

Model thinking (364 chars):

````text
This function: eax = 0; if n <= 0 return 0; ecx = 1; loop: edx = ecx*ecx; eax += edx; ecx++; if ecx <= n jump loop. So sums k^2 for k = 1..n. That's n(n+1)(2n+1)/6.

f(6) = 1+4+9+16+25+36 = 91. Check: 6*7*13/6 = 91. Yes.

Note: the loop condition — for n=1: ecx=1, edx=1, eax=1, ecx=2, cmp 2 <= 1 false, done. Returns 1. Good.

Edge: n <= 0 returns 0.

Answer: 91.
````

Answer:

````markdown
## Analysis

**Tracing the code:**

```asm
xor  eax, eax        ; sum = 0
test edi, edi
jle  .done           ; if n <= 0, return 0
mov  ecx, 1          ; k = 1
.loop:
mov  edx, ecx
imul edx, ecx        ; edx = k*k
add  eax, edx        ; sum += k*k
add  ecx, 1          ; k++
cmp  ecx, edi
jle  .loop           ; while k <= n
.done:
ret
```

**What it computes:**

$$f(n) = \sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}\quad (n \ge 1),\qquad f(n)=0 \text{ for } n \le 0$$

The `jle` guard makes it return 0 for non‑positive inputs (no unsigned underflow bug, since it's a signed compare), and the loop is inclusive of `n` because the comparison happens *after* the increment.

**f(6):** 1 + 4 + 9 + 16 + 25 + 36 = 91, which matches 6·7·13/6 = 91.

ANSWER: 91
````

| Check | Expected | Actual | Result |
|---|---|---|---|
| f(6) | 91 (sum of squares 1..6) | 91 | ✅ |
| explanation | sum of squares | found | ✅ |

</details>

All 6 answers (2 per reasoning level): [results/extra/reverse_asm.md](results/extra/reverse_asm.md).

### Cyber-security benchmark (inputs and outputs)

[results/cyber/](results/cyber/README.md) has one page per cyber task with the exact input, the expected answer, the grading rules and every
machine's full answers. The tasks are a Flask code review, auth.log forensics, an XOR CTF, a Sigma rule, path-traversal-safe code and an authorized port scanner.

| Machine | Cyber score, off / low / high |
|---|---|
| Mac Studio M5 Ultra | 0.92 / 0.99 / 1.00 |
| M5 Max 128GB | 0.92 / 1.00 / 1.00 |
| M5 Pro 48 GB | 1.00 / 1.00 / 1.00 |

### Read the actual prompts and outputs

Readable transcripts (prompt, parameters, model thinking, full answer, score) for every request:

| Machine | Quality (66 answers) | Speed | Reasoning levels | Vision | Long context |
|---|---|---|---|---|---|
| Mac Studio M5 Ultra | [quality](results/studio-m5-ultra/transcripts/quality.md) | [speed](results/studio-m5-ultra/transcripts/speed.md) | [reasoning](results/studio-m5-ultra/transcripts/reasoning.md) | [vision](results/studio-m5-ultra/transcripts/vision.md) | [long context](results/studio-m5-ultra/transcripts/longctx.md) |
| M5 Max 128GB | [quality](results/m5-max-128gb/transcripts/quality.md) | [speed](results/m5-max-128gb/transcripts/speed.md) | [reasoning](results/m5-max-128gb/transcripts/reasoning.md) | [vision](results/m5-max-128gb/transcripts/vision.md) | [long context](results/m5-max-128gb/transcripts/longctx.md) |
| M5 Pro 48 GB | [quality](results/m5-pro-48gb/transcripts/quality.md) | [speed](results/m5-pro-48gb/transcripts/speed.md) | [reasoning](results/m5-pro-48gb/transcripts/reasoning.md) | [vision](results/m5-pro-48gb/transcripts/vision.md) | [long context](results/m5-pro-48gb/transcripts/longctx.md) |

Regenerate them with `python3 bench/transcripts.py`.

IP addresses are masked in every published file (prompts, answers, test cases). The test log uses `<ATTACKER_IP>`, `<OTHER_ATTACKER_IP>` and `<INTERNAL_IP>`;
all other addresses, including example subnets the models wrote, are `<IP>`. The graders use the same labels, and re-grading the masked results gives identical scores. `bench/mask_ips.py` applies the masking.

### What each file holds (inputs and outputs)

| File | One line per | Contains |
|---|---|---|
| `results/<mac>/quality.jsonl` | graded answer | task, effort, the exact request body (prompt + parameters), full reasoning, full answer, score and scorer note, tokens, time, tok/s |
| `results/<mac>/speed.jsonl` | speed request | prompt, request, full output, tokens, time, tok/s |
| `results/<mac>/speed_summary.jsonl` | speed run | code / prose / think / 3-parallel tok/s |
| `results/<mac>/reasoning.jsonl` | effort setting | request, full reasoning and answer, thinking length, score |
| `results/<mac>/vision.jsonl` + `vision_input.png` | vision check | the image sent, question, answer, pass/fail |
| `results/<mac>/longctx.jsonl` | long-context run | haystack description (regenerated from seed), answer, prompt tokens, time, pass/fail |
| `results/<mac>/memory.jsonl` | snapshot | RAM, GPU alloc / in use, wired limit, Splash RSS, swap, SSD prompt cache, loaded model |
| `bench/tasks.py` | – | all 11 task prompts and their scorers (unit tests, regexes, JSON checks) |

## Muse Glimmer 1.5 30B on the Mac Studio

Tested 2026-12-27 on the Mac Studio M5 Ultra 96 GB with the same scripts as Qwen4 (`results/studio-m5-ultra-glimmer-oq4e/`,
`results/studio-m5-ultra-glimmer-oq8e/`, transcripts included).

**Setup.** Model `mlx-community/Muse-Glimmer-1.5-30B-oQ4e` (20.6 GB) or `merge-pt/Muse-Glimmer-1.5-30B-oQ8e` (33.5 GB); draft
`meta-models/Muse-Glimmer-1.5-30B-assistant` (Meta's DFlash2 draft, BF16, 5.5 GB); card in [configs/glimmer-studio/](configs/glimmer-studio/).
LM Studio's Splash 1.9.3 lists `muse_glimmer` among its supported architectures. Sampling: temperature 1.0, top_p 0.95, top_k 64 (the model's defaults).
Glimmer's reasoning levels are low / medium / high / xhigh (no "off"); the template sends them as "Reasoning strength 8 / 32 / 256 / 512".

**Draft compatibility.** Splash refused the community drafts `kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-8bit` and `-MLX-4bit`:
"expected a BF16 draft tensor, but layers.0.attention_conv.kernel_projection.weight is U32, as a draft quantized before stores it".
Those compressed drafts are made for LM Studio's oMLX engine. Meta's BF16 original loads and attaches.

**Speed (tokens/s)**

| Build | Code | Prose | With thinking | 3 at once |
|---|---:|---:|---:|---:|
| oQ4e + Meta BF16 draft | 290 | 107 | 201 | 292 |
| oQ8e + Meta BF16 draft | 165 | 76 | 144 | 210 |
| *Qwen4-35B-A3B oQ8e, for reference* | *398* | *200* | *319* | *455* |

Glimmer is dense (all 30B weights read per token), so the 8-bit build is about 40% slower than 4-bit; Qwen4 activates about 3B per token.
Sampling differs between the models (temperature 1.0 vs 0.6), which can change how many draft tokens are accepted.

**Quality (oQ4e, 11 tasks × 2 runs)**

| Reasoning | Overall | Code / game | Cyber | Reasoning puzzle | Avg time |
|---|---:|---:|---:|---:|---:|
| low | 0.90 | 1.00 | 0.82 | 1.00 | 3.5 s |
| high | 1.00 | 1.00 | 1.00 | 1.00 | 14.0 s |
| xhigh | 1.00 | 1.00 | 1.00 | 1.00 | 16.6 s |

Misses at low: both XOR CTF runs (wrong flag) and one code review that did not name the hard-coded secret. No empty answers and no
answer hit the token cap. Reasoning levels are honoured (code review task, thinking characters): low 822 · medium 4,230 · high 14,063 · xhigh 16,828.

**Long context and memory (oQ4e).** The 188K-token test text (161,195 Glimmer tokens) was answered correctly in 92 s (1,754 prompt tokens/s).
VRAM: 22.6 GB idle, 23.0 GB under load, 26.0 GB allocated at the peak of the long prompt; RAM used 41.7–43.0 GB of 96 GB (whole machine),
no swap growth. The oQ8e build held 34.9 GB VRAM idle.

