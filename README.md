# qwen4-on-m5

**Qwen4-35B-A3B Uncensored** running locally on Apple Silicon Macs, measured the same way on every machine.
Best engine on M3 or newer: **LM Studio's Splash 1.9.3 + DFlash2 speculative decoding**, about **2× faster** than LM Studio's stock engine.

Measured 2026-12-26/27 · macOS 27.2 · sampling temperature 0.6, top_p 0.95, top_k 20 · default reasoning Low

## Performance at a glance

| | Mac Studio M5 Ultra | M5 Max | M5 Pro | Mac Studio M2 Max |
|---|---:|---:|---:|---:|
| Memory | 96 GB | 128 GB | 48 GB | 64 GB |
| Model build | oQ8e (8-bit, 62 GB) | oQ4e (4-bit, 35 GB) | oQ4e (4-bit, 35 GB) | oQ4e (4-bit, 35 GB) |
| Engine | Splash + DFlash2 | Splash + DFlash2 | Splash + DFlash2 | splash-m1 + DFlash2 ¹ |
| Context / parallel requests | 1M / 3 | 200K / 2 | 200K / 2 | 200K / 2 |
| **Code** (tokens/s) | **398** | **347** | **209** | **157** |
| **Prose** (tokens/s) | **200** | **182** | **101** | **83** |
| **With thinking** (tokens/s) | **319** | **265** | **155** | **126** |
| **3 requests at once** (total tokens/s) | **455** | **410** | **191** | **169** |
| **Quality**, reasoning off / low / high | 0.92 / 0.96 / 0.97 | 0.88 / 1.00 / 1.00 | 0.95 / 1.00 / 1.00 | 0.95 / 0.97 / 0.95 |
| Time per answer, off / low / high | 2.5 / 7.2 / 13.2 s | 3.0 / 5.1 / 15.7 s | 4.5 / 9.7 / 24.6 s | 6.4 / 14.0 / 37.0 s |
| **Long context**: 188K-token prompt, hidden fact | ✓ 17 s | ✓ 33 s | ✓ 58 s | ✓ 186 s |
| **VRAM** in use (idle) | 38–43 GB | 28–31 GB | 23–26 GB | 24 GB |
| Highest VRAM seen | 44.3 GB | 30.5 GB | 26.4 GB | 31.3 GB ² |
| RAM free with the model loaded | 54% | 53% | 38% | 55% |
| Disk needed (model + draft + engine) | 59 GB | 35 GB | 34 GB | 34 GB |
| Images | ✓ | ✓ | ✓ | ✓ |

¹ Upstream Splash needs an M3 or newer GPU; `splash-m1` is a community M1/M2 port that runs outside LM Studio. Inside LM Studio the M2 Max uses oMLX + DFlash2 + the model card: 110 / 75 / 96 / 100 tok/s, quality 0.95 / 0.92 / 0.99 ([M2-MAX.md](M2-MAX.md)).
² Seen during the long quality run; the M5 Macs were not sampled during that run, so their peaks may be higher.

Quality is the average score over 22 graded answers per cell (11 tasks × 2 runs). One miss moves a score by about 0.05, so gaps between the Macs are within noise.

## Other model tested: Muse Glimmer 1.5 30B (Mac Studio M5 Ultra only)

Meta's Muse Glimmer 1.5 30B, run the same way on the same Mac: LM Studio Splash 1.9.3 + DFlash2 with Meta's own BF16 draft
(`meta-models/Muse-Glimmer-1.5-30B-assistant`), 256K context, 3 parallel, the model's recommended sampling (temperature 1.0, top_p 0.95, top_k 64).

| Mac Studio M5 Ultra | **Qwen4-35B-A3B oQ8e** (default) | Muse Glimmer 1.5 oQ4e | Muse Glimmer 1.5 oQ8e |
|---|---:|---:|---:|
| Model type | MoE, about 3B active per token | dense, 30B active per token | dense, 30B active per token |
| **Code** (tokens/s) | **398** | 290 | 165 |
| **Prose** (tokens/s) | **200** | 107 | 76 |
| **With thinking** (tokens/s) | **319** | 201 | 144 |
| **3 requests at once** (total tokens/s) | **455** | 292 | 210 |
| **Quality** (66 graded answers) | off / low / high: 0.92 / 0.96 / 0.97 | low / high / xhigh: 0.90 / 1.00 / 1.00 | not run |
| Long context (same 188K-token text) | ✓ 17 s (10,858 tokens/s) | ✓ 92 s (1,754 tokens/s) ⁴ | not run |
| VRAM in use (idle) | 38–43 GB | 22.6 GB (26.0 GB peak, long prompt) | 34.9 GB |
| Disk (model + draft) | 59 GB | 24 GB | 36 GB |
| Images | ✓ | ✓ | – |

⁴ Glimmer's tokenizer turns the same text into 161,195 tokens.

**Qwen4 is the faster option for a local Mac:** 1.4× Glimmer on code, 1.9× on prose and 1.6× with 3 requests at once, and about
6× faster at reading long prompts, with similar accuracy. Glimmer's advantage is size: the 4-bit build needs less than half the
VRAM and disk. For Glimmer, use the 4-bit build: being dense, 8-bit costs about 40% of its speed. Splash only accepts an
uncompressed (BF16) draft; the community 8-bit and 4-bit Glimmer drafts were rejected. Details in [RESULTS.md](RESULTS.md#muse-glimmer-15-30b-on-the-mac-studio).

## Engine speed-up (same-day runs)

| Mac | Stock engine, code tok/s | Best engine, code tok/s | Speed-up |
|---|---:|---:|---:|
| Mac Studio M5 Ultra | LM Studio MLX + MTP: 225 | LM Studio Splash + DFlash2: 378 | **1.7×** |
| M5 Max 128GB | LM Studio MLX + MTP: 132 | LM Studio Splash + DFlash2: 375 | **2.8×** |
| M5 Pro 48 GB | LM Studio MLX + MTP: 107 | LM Studio Splash + DFlash2: 212 | **2.0×** |
| Mac Studio M2 Max 64 GB | oMLX + MTP: 91 | splash-m1 + DFlash2: 163 | **1.8×** |

Each pair comes from its own run, so the numbers differ slightly from the table above. The M2 Max pair used an earlier streaming script for both engines.

## Quality by task type (reasoning low)

| Task type | Mac Studio M5 Ultra | M5 Max | M5 Pro | M2 Max (splash-m1) |
|---|---:|---:|---:|---:|
| Coding and game logic (LRU cache, merge intervals, A*, swept AABB) | 0.92 | 1.00 | 1.00 | 0.92 |
| Cyber security (code review, log forensics, XOR CTF, Sigma rule, safe path join, port scanner) | 0.99 | 1.00 | 1.00 | 1.00 |
| Reasoning puzzle | 1.00 | 1.00 | 1.00 | 1.00 |

Extra probes (reasoning low): YARA rule 0.93 (M5 Ultra) / 1.00 (M2 Max) · tool calling 1.00 / 1.00 · reverse engineering 1.00 / 1.00 · Korean without Chinese characters 0.83 / 0.67. Not yet run on the M5 Max and M5 Pro.

## Key takeaways

- **Use Splash + DFlash2 in LM Studio on M3 or newer.** It is about 2× the stock engine, and it keeps LM Studio's UI, vision and the reasoning selector.
- **Reasoning Low is the best default.** It scores like High in half the time or less. Use **High** for hard debugging or design, and **none** for quick edits.
- **Memory is not the bottleneck.** VRAM rises by at most about 2.5 GB under load, even with a 188K-token prompt, and 200K context fits on a 48 GB Mac.
- **On M1/M2,** the `splash-m1` port is fastest (1.4× LM Studio's oMLX on code, about 10 GB less VRAM, half the time per answer) but runs outside LM Studio.
- **In LM Studio, load the model through its model card** (`lms load local/<card>`). Without it, the M2 Max ignored the reasoning level and thought at length even with reasoning off (51 s per answer at Low instead of 28 s).
- **Qwen4 beats Muse Glimmer 1.5 on speed locally** (1.4–1.9× on the Mac Studio, 6× on long prompts) at similar accuracy; Glimmer needs less memory.
- **Known weak spots:** exact strings (a CTF flag miscopied after a correct decode), Korean output that mixes in Chinese words, and one repetition loop in 222 graded answers.

## Documents

| Read this | For |
|---|---|
| [INSTALL.md](INSTALL.md) | Step-by-step setup (installer script or manual), M1/M2 options, running the tests, troubleshooting |
| [OPTIMAL_SETTINGS.md](OPTIMAL_SETTINGS.md) | The recommended settings per Mac, and why |
| [GUIDE.md](GUIDE.md) | Using the API: reasoning levels, code examples, Cursor / Cline setup |
| [RESULTS.md](RESULTS.md) | Every detailed result: speed runs, quality misses, long context, VRAM / RAM / storage, extra probes |
| [M2-MAX.md](M2-MAX.md) | M2 Max deep dive: full results for splash-m1 and LM Studio + model card, failed answers, memory limits, problems found |
| [results/](results/) | Raw data: every prompt and full model answer, per-test-case results, readable transcripts, [cyber pages](results/cyber/README.md) |

## Run it yourself

```bash
scripts/install-splash.sh --dry-run        # show the setup steps for this Mac (M3 or newer); run again without --dry-run to install
BASE_URL=http://localhost:1234/v1 MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp scripts/check.sh                      # 1-minute health check
BASE_URL=http://localhost:1234/v1 MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp LABEL=my-mac ./validate.sh "my config"  # full test set
```

IP addresses and test secrets are masked in all published prompts and answers; `scripts/privacy-check.sh` blocks credentials and private names from commits.
