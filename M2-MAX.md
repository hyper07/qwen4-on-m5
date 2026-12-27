# Mac Studio M2 Max 64 GB

[← back to README](README.md) · Splash itself needs an M3 or newer GPU; this page covers what works on M1/M2.


Tested 2026-12-26 and 2026-12-27 on a Mac Studio with an M2 Max (30-core GPU), 64 GB of memory and macOS 27.2.
LM Studio 0.4.32 with the oMLX 0.12.0 runtime (it bundles oMLX 0.8.8). Model: `dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp`.

**Upstream Splash does not run on M1 or M2.** Splash 1.9.2 stops with "Splash needs Apple GPU family 9 or newer (M3 or later)";
the M2 Max is GPU family 8. The unofficial port [paperniuk/splash](https://github.com/paperniuk/splash) (`splash-m1`, release 1.9.2-m1, Metal kernels written for M1/M2 GPUs) does run, and it was the fastest engine tested here.

## Full results with the repo's test scripts (2026-12-27)

These runs used the same `bench/` scripts, prompts and grading as the M5 Macs, so they compare directly with the main README.
Two setups: **splash-m1 + DFlash2** (outside LM Studio) and **LM Studio oMLX + DFlash2 with the model card** loaded.

### Speed (tokens/s, reasoning Low)

| Setup | Code | Prose | With thinking | 3 at once (total) |
|---|---:|---:|---:|---:|
| **splash-m1 + DFlash2** | **157** | **83** | **126** | **169** |
| LM Studio oMLX + DFlash2 + model card | 110 | 75 | 96 | 100 |

### Quality (22 graded answers per cell)

| Setup | Off | Low | High |
|---|---:|---:|---:|
| splash-m1 | 0.95 | 0.97 | 0.95 |
| LM Studio + model card | 0.95 | 0.92 | 0.99 |

| Task type, reasoning Low | splash-m1 | LM Studio + card |
|---|---:|---:|
| Coding and game logic | 0.92 | 0.92 |
| Cyber security | 1.00 | 0.92 |
| Reasoning puzzle | 1.00 | 1.00 |

**What failed:**

| Setup | Level | Task | Result |
|---|---|---|---|
| splash-m1 | Off | XOR puzzle (CTF) | Wrong flag |
| splash-m1 | Off | Code review | Missed the hard-coded secret |
| splash-m1 | Low | A* pathfinding | Passed 2 of 6 tests |
| splash-m1 | High | Port scanner | Hit the 16,000-token limit before finishing the code |
| LM Studio + card | Off | Swept-AABB collision | Passed 6 of 7 tests |
| LM Studio + card | Off | XOR puzzle (CTF) | Wrong flag |
| LM Studio + card | Low | LRU cache | Passed 2 of 6 tests |
| LM Studio + card | Low | XOR puzzle (CTF) | Wrong flag |
| LM Studio + card | High | Log forensics | Wrong IP address |

### Reasoning levels and the model card

Average time per quality answer, 2 requests at once:

| Setup | Off | Low | High |
|---|---:|---:|---:|
| splash-m1 | 6.4 s | 14.0 s | 37.0 s |
| LM Studio + model card | 13.2 s | 27.5 s | 63.1 s |
| LM Studio, no card | 64.7 s | 50.6 s | 61.5 s |

Average thinking per answer, in characters:

| Setup | Off | Low | High |
|---|---:|---:|---:|
| splash-m1 | 0 | 1.7K | 8.2K |
| LM Studio + model card | 0 | 1.8K | 7.9K |
| LM Studio, no card | 7.5K | 5.6K | 7.6K |

**Without the model card, LM Studio ignores the reasoning level** and the model thinks at length even when reasoning is off.
After every LM Studio restart, load the model through its card; the plain model name skips it:

```bash
lms load local/qwen4-35b-a3b-uncensored-oq4e --identifier qwen4-35b-a3b-uncensored-oq4e-mtp -y
```

### Long context, memory and extra tests

| Setup | 188K-token prompt, hidden fact | Prompt tokens/s |
|---|---:|---:|
| splash-m1 | ✓ 186 s | 1,013 |
| LM Studio (no card) | ✓ 311 s | 605 |

An earlier LM Studio result of 85 s was helped by its prompt cache; the 311 s run used new text.

| Setup | VRAM idle | Highest VRAM seen | RAM free, model loaded | Disk needed |
|---|---:|---:|---:|---:|
| splash-m1 | 24 GB | 31.3 GB (long quality run) | 55% | 34 GB |
| LM Studio | 33–35 GB | 39.0 GB (earlier 2-request test) | 37–41% | not measured |

oMLX's on-disk prompt cache grew from 9 to 26 GB during these tests (`~/.lmstudio/.internal/prompt-cache`, safe to delete with LM Studio closed).

| Extra test (off / low / high) | splash-m1 | LM Studio (no card) |
|---|---:|---:|
| YARA rule | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| Tool calling | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| Reverse engineering | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| Korean without Chinese characters | 0.83 / 0.67 / 0.83 | 0.67 / 0.83 / 0.67 |

Not measured yet: long context and extra tests in LM Studio *with* the model card, and disk use for the LM Studio setup.

## Earlier runs (streaming script)

### How speed was measured on the M2 Max

All M2 Max tests after 2026-12-27 13:30 used a test-only API key and generated inputs. The M2 Max numbers come from a separate streaming script, not `validate.sh`, so they are not directly comparable with the M5 rows:
- **Code:** write an LRU cache class, reasoning `none`, up to 1,500 tokens
- **Prose:** a 500-word essay, reasoning `none`, up to 1,500 tokens
- **With thinking:** a box-packing puzzle, reasoning `high`, up to 4,000 tokens
- **3 parallel:** three requests at once, total tokens/s

Speed is counted from the first streamed token to the last. Each test ran twice; where the two runs differ, both values are shown as a range.

### Speed on the M2 Max (tokens/s)

| Engine and model | Code | Prose | With thinking | 3 parallel (total) |
|---|---:|---:|---:|---:|
| **splash-m1 1.9.2-m1 + DFlash2 (incoai draft), 200K / 2 parallel** | **163–164** | **83** | **111–116** | **173** |
| LM Studio oMLX + DFlash2 (incoai draft), set in the LM Studio UI, 200K / 2 parallel | 105–109 | 82–90 | 92 | 106 |
| same, an earlier run | 97–99 | 81–83 | 91–92 | 95 |
| same, 400K / 4 parallel | 100–104 | 78 | 93 | 118 |
| oMLX 0.8.8 run outside LM Studio + DFlash2, incoai draft | 107 | 76 | 94 | 120 |
| same, RadixArk draft | 105 | 72 | 95 | 118 |
| same, incoai draft quantized to 8-bit, block 16 | 108–113 | 74–77 | 90–95 | 124 |
| oMLX 0.8.8 + MTP (same server) | 91 | 78 | 83 | 113 |
| LM Studio oMLX + MTP (LM Studio's own stats counter) | ~90 | ~83 | ~86 | ~115 |
| LM Studio mlx-llm 1.16.1 engine (no draft) | 41 | – | – | – |
| MTPLX 3.2.0, `Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16` ³ | 86–103 | 65 | 86 | 102 |
| GGUF Q4_K_M, LM Studio llama.cpp 2.90.0, no draft | 54 | 54 | 53 | 69 |
| GGUF Q4_K_M + DFlash2 GGUF draft, 3 tokens | 63 | 42 | 54 | 74 |

³ A different model: the regular (not uncensored) Qwen4, packed for the MTPLX app.

What the M2 Max results show:
- **splash-m1 is the fastest engine on the M2 Max.** Its own log showed 127 tok/s per request with two code requests running at once and 4.6 tokens accepted per draft cycle.
- **DFlash2 beats MTP on code and thinking, not on prose.** Prose drafts are accepted less often, so the gain disappears.
- **The two DFlash2 drafts are close.** incoai was slightly ahead of RadixArk on code and prose.
- **Tuning made no measurable difference.** 8-bit draft weights, block size 4 or 16, `verify_mode: dflash`: every variant landed within run-to-run noise (102–124 for 3 parallel). The oMLX log still reported `block=8` when block 16 was set, so that setting appears to be ignored.
- **GGUF is slower on the M2 Max.** llama.cpp with or without DFlash2 was well behind the MLX builds.
- **MTPLX was slower here than LM Studio + DFlash2.** No speed tuning (`mtplx tune`) was run, though.

### Setup on the M2 Max: splash-m1 (fastest)

1. Install the port (release 1.9.2-m1; the installer checks the archive's SHA-256 and puts everything under `~/Library/Application Support/Splash-M1`):
   `curl -fsSL https://github.com/paperniuk/splash/releases/download/1.9.2-m1/install-m1.sh | SPLASH_BIN_DIR=$HOME/.local/bin sh`
2. The oQ4e folder ships only a tiktoken tokenizer, which Splash does not load. Put the standard tokenizer from Qwen's repo in the Hugging Face cache (5 small files):
   `hf download Qwen/Qwen4-35B-A3B --revision c93e56b88723044caa5fb44d752795e41f7a0cc8 --include "tokenizer-compat/*"`
3. Unload the model from LM Studio first: two 35 GB copies do not fit in 64 GB.
4. Serve it with the local DFlash2 draft:
   ```bash
   splash-m1 serve --model dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp \
     --model-dir ~/.lmstudio/models/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp \
     --draft-model ~/.lmstudio/models/incoai/Qwen4-35B-A3B-DFlash2 \
     --host 127.0.0.1 --port 8000 --api-key <key> --max-context 200K --max-concurrent-requests 2
   ```
   Ready in about 30 s. On this GPU it picks int8 KV cache and bf16 activations by itself.

### Setup on the M2 Max (LM Studio UI)

1. Download `dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp` and the draft `incoai/Qwen4-35B-A3B-DFlash2` (about 790 MB) into `~/.lmstudio/models/`.
2. Select the oMLX runtime for safetensors models: `lms runtime select omlx-mac-arm64-apple-metal-advsimd@0.12.0`. It runs about twice as fast as the mlx-llm engine (85 vs 41 tok/s).
3. In LM Studio, open the model's load settings, turn on DFlash speculative decoding and pick `incoai/Qwen4-35B-A3B-DFlash2` as the draft. Set the context to 200K and 2 parallel, then load. (400K / 4 also loads, but long prompts are refused well before 400K on 64 GB.)
   - This only works from the UI. The CLI flag `--speculative-draft-simple` is ignored on oMLX.
   - LM Studio saves the choice in `~/.lmstudio/.internal/user-concrete-model-default-config/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp.json`
     (`draftDflashSidecar: true`, `draftModel: incoai/Qwen4-35B-A3B-DFlash2`).
4. After a restart, reload it with no speculative flags so that the saved DFlash setting is used:
   `lms load qwen4-35b-a3b-uncensored-oq4e-mtp --identifier qwen4-35b-a3b-uncensored-oq4e-mtp -c 200000 --parallel 2 -y`
5. To check: LM Studio's server log (`~/.lmstudio/server-logs/`) shows `DFlash drafter attached to engine ... kind=dflash2`.

Requests use reasoning `low` by default (the same OpenAI-compatible API as in [GUIDE.md](GUIDE.md)).

### GPU memory on the M2 Max (200K context, 2 parallel)

Measured after a Docker Desktop restart, which cleared swap (2.7 GB).

| Engine | VRAM in use, idle | VRAM in use, under load (2 parallel) | Peak VRAM allocated | GPU memory limit |
|---|---:|---:|---:|---:|
| **splash-m1 + DFlash2** | **24.3 GB** (27.7 allocated) | **26.8 GB** median, 26.9 max (28.2 allocated) | **29.5 GB** (188K prompt) | 51.8 GB |
| LM Studio oMLX + DFlash2 | 35.3 GB (38.1 allocated) | 37.6 GB median, 39.0 max (40.2 allocated) | 45.5 GB (188K prompt) | 51.8 GB |

splash-m1 keeps the model's 11 GB per-layer embedding table on the SSD, which is most of the difference. System RAM free: 55% idle with splash-m1, 41% with oMLX.

The first measurement below was taken earlier, before the Docker restart, while swap was full (about 25 GB).

Apple Silicon has no separate VRAM: "VRAM" here is unified memory the GPU holds, read from the IOKit AGX counters (`In use system memory`, `Alloc system memory`), sampled every 0.5 s.
Docker (about 15.5 GB) was running on the same Mac.

| VRAM in use, idle | VRAM in use, under load (2 parallel) | Peak VRAM allocated | GPU memory limit |
|---:|---:|---:|---:|
| 35.4 GB (38.4 GB allocated) | 38.0 GB median, 39.2 GB max (41.5 GB allocated) | 42.6 GB (100K-token prompt; 41.3 GB in use) | 51.8 GB ¹ |

(oMLX, before the Docker restart.)

¹ macOS default for 64 GB (`iogpu.wired_limit_mb` = 0; Metal `recommendedMaxWorkingSetSize` = 55.66 × 10⁹ bytes). oMLX applies its own tighter limit, see below.

System RAM free: 31% idle, 26–27% under load. Swap stayed at about 25 GB, left over from earlier tests that loaded two engines at once.

### Long context on the M2 Max (`bench/longctx.py` haystack, needle ORCHID-7731)

| Engine | Prompt | Result | Time | Prompt tokens/s | Peak VRAM allocated |
|---|---:|---|---:|---:|---:|
| splash-m1 + DFlash2 | 187,961 tokens | ✓ ORCHID-7731 | 185 s | 1,014 | 29.5 GB |
| LM Studio oMLX + DFlash2, after the Docker restart | 187,960 tokens | ✓ ORCHID-7731 | 85 s ⁴ | 2,218 ⁴ | 45.5 GB |
| LM Studio oMLX + DFlash2, before the Docker restart | 99,760 tokens | ✓ ORCHID-7731 | 157 s | 635 | 42.6 GB |
| LM Studio oMLX + DFlash2, before the Docker restart | 187,960 tokens | ✗ refused before it ran | – | – | – |

⁴ Probably helped by oMLX's prompt cache: the earlier 99,760-token prompt shares its first ~70K tokens with this one. A cold run reads about 635 tokens/s, as in the 100K row.

Before the Docker restart, the 188K prompt was refused by oMLX's prefill memory guard. It needed about 38.47 GB (33.81 GB in use + 4.66 GB for KV cache and attention), against a prefill limit of 38.46 GB: a dynamic ceiling of 41.81 GB, which is what macOS and the other apps leave free, minus a 3.34 GB safety margin.
Raising LM Studio's model-loading guardrail to 55 GB (custom) did not change this, because the prefill guard follows the RAM that is actually free. With 15.5 GB in Docker and full swap, prompts up to about 100K–150K tokens worked. After restarting Docker Desktop (its VM dropped from 38 GB to 1.9 GB and swap from 25 GB to 2.7 GB), the 188K prompt ran. Docker Desktop's memory limit was 47 GB, and its Linux file cache grows toward it; lowering the limit to 12–16 GB keeps that memory for the model.

### Vision on the M2 Max

| Test | Reasoning | Result | Time |
|---|---|---|---:|
| oMLX: repo shape image (`bench/vision.py`: red circle, blue square) | none | ✓ "A red circle and a blue square." | 0.9–2.8 s |
| Same | low | ✓ "The image contains a red circle and a blue square." | 0.7–0.9 s |
| Real 2424×2274 screenshot of a business form, asked for 9 fields as JSON | low | ✓ 9 of 9 fields exact | 16 s (3,906 prompt tokens) |
| splash-m1: repo shape image | none / low | ✓ "A red circle and a blue square." | 0.2 / 0.5 s |

### Problems found on the M2 Max

| Error | Cause and fix |
|---|---|
| `Splash needs Apple GPU family 9 or newer (M3 or later)` | Hardware limit of upstream Splash. Use the `splash-m1` port (setup above) or oMLX + DFlash2. |
| `Model '...' (34.91GB) does not fit under the dynamic memory ceiling (6.52GB)` | A second copy of the model was already loaded by another process (here a separate oMLX server). Only one 35 GB copy fits in 64 GB: stop the other process first. |
| MTP greyed out in LM Studio | The model has no `mtp.*` tensors. For example, `lmstudio-community/Qwen4-35B-A3B-MLX-4bit` has the MTP config but 0 MTP tensors. Use an `-mtp` build. |
| `oMLX Draft MTP requires a model with detected bundled MTP weights` | Loading the MTPLX pack with MTP in LM Studio: LM Studio does not recognize its separate `mtp.safetensors`. |
| `SwitchLinear.to_quantized() got an unexpected keyword argument 'hadamard_block'` | The MTPLX packs rotate their 4-bit experts with a Hadamard transform. The MLX version inside LM Studio's oMLX engine cannot undo it, so the pack only loads in MTPLX. |
| MTPLX `inspect`: `trust-remote-code-refused`, `can_run: false` | LM Studio's download of the MTPLX pack skipped the `tokenizer-compat/` folder. After adding those 5 files from Hugging Face, `mtplx inspect` reports `verified`. |
| `dflash-mlx` 0.1.8 | No Qwen4 support (Qwen3.5/3.6/3.8 and Gemma 4 only). |
| splash-m1: `it holds only a tiktoken tokenizer, which Splash does not load` | Download Qwen/Qwen4-35B-A3B's `tokenizer-compat/` into the Hugging Face cache (setup step 2). |
| `oMLX prefill memory guard rejected this prompt` | The prompt plus its KV cache would exceed what is free. See the long-context section above. |
