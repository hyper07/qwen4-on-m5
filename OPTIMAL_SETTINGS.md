# Optimal settings

The settings that tested best for **Qwen4-35B-A3B Uncensored** (bulletshimeji oQ8e / oQ4e MTP builds), and the
measurements behind them. Install steps are in [INSTALL.md](INSTALL.md); summary in [README.md](README.md), details in [RESULTS.md](RESULTS.md) and
[results/SUMMARY.md](results/SUMMARY.md).

## Per machine

| Setting | Mac Studio M5 Ultra 96 GB | M5 Max 128GB | M5 Pro 48 GB | Mac Studio M2 Max 64 GB |
|---|---|---|---|---|
| Model | Uncensored **oQ8e**-mtp (57.8 GB on disk) | Uncensored **oQ4e**-mtp (32.9 GB) | Uncensored **oQ4e**-mtp (32.9 GB) | Uncensored **oQ4e**-mtp (dsif2012) |
| Engine | LM Studio **Splash 1.9.3** | Splash 1.9.3 | Splash 1.9.3 | **splash-m1 1.9.2-m1** (community M1/M2 port); LM Studio oMLX 0.12.0 as the in-app option |
| Speculative decoding | **DFlash2** `RadixArk/Qwen4-35B-A3B-Dflash2` | DFlash2 RadixArk | DFlash2 RadixArk | DFlash2 `incoai/Qwen4-35B-A3B-DFlash2` |
| Context | 1,000,000 | 200,000 | 200,000 | 200,000 |
| Parallel requests | 3 | 2 | 2 | 2 |
| Default reasoning | Low | Low | Low | Low |
| Memory guard | default | default | **custom ~44 GB** | default |
| GPU memory limit | raised to 88,064 MB (optional) | macOS default | macOS default | macOS default |
| Measured speed (code / prose / think / 3 parallel, tok/s) | 398 / 200 / 319 / 455 | 347 / 182 / 265 / 410 | 209 / 101 / 155 / 191 | 157 / 83 / 126 / 169 (LM Studio oMLX + card: 110 / 75 / 96 / 100) |
| Quality (off / low / high, 66 graded answers) | 0.92 / 0.96 / 0.97 | 0.88 / 1.00 / 1.00 | 0.95 / 1.00 / 1.00 | 0.95 / 0.97 / 0.95 (splash-m1) |
| VRAM in use, idle | 38–43 GB | 28–31 GB | 23–26 GB | 24.3 GB (oMLX: 35.3 GB) |


Why these values:
- **oQ8e on 96 GB, oQ4e below.** The oQ8e build needs about 62 GB loaded; on 48–64 GB only oQ4e fits. The oQ4e Macs scored
  within noise of the oQ8e Studio (one answer out of 22 moves a score by about 0.05).
- **Context.** Splash's KV cache is small: a 187,961-token prompt on the 48 GB M5 Pro peaked at 34.7 GB RAM (42% free)
  and answered correctly in 58 s. 200K is safe on 48 GB; 1M runs on the 96 GB Studio with oQ8e.
  Going from 64K to 200K on the M5 Pro cost about 1–11% speed (212 → 209 code, 113 → 101 prose).
- **Parallel.** 3 at once on the Studio gives 455 tok/s total vs 398 for one request; more slots mainly help throughput
  for several apps at once.
- **Memory guard on 48 GB.** LM Studio's default ("high") refuses the 35 GB model; a custom threshold of about 44 GB loads it
  under macOS's default GPU limit with no `sysctl` change.

## Engine choice (measured)

| Mac | Engine | Code | Prose | Think | 3 parallel |
|---|---|---:|---:|---:|---:|
| Mac Studio M5 Ultra | LM Studio stock MLX + MTP depth 2 | 225 | 164 | 197 | 304 |
| Mac Studio M5 Ultra | LM Studio oMLX + DFlash2 (block 4) | 316 | 180 | 260 | 327 |
| Mac Studio M5 Ultra | **LM Studio Splash 1.9.3 + DFlash2** | **398** | **200** | **319** | **455** |
| Mac Studio M5 Ultra | standalone Splash, tuned (`--kv-format nvfp4 --ple-memory off`) | 457 | 219 | 341 | 498 |
| M5 Pro 48 GB | LM Studio stock MLX + MTP depth 2 | 107 | 91 | 103 | 108 |
| M5 Pro 48 GB | **LM Studio Splash 1.9.3 + DFlash2** | **212** | **113** | **167** | **201** |
| M2 Max 64 GB | LM Studio oMLX + MTP (earlier streaming script) | 91 | 78 | 83 | 113 |
| M2 Max 64 GB | LM Studio oMLX + DFlash2 + model card (200K, 2 parallel) | 110 | 75 | 96 | 100 |
| M2 Max 64 GB | **splash-m1 1.9.2-m1 + DFlash2** (200K, 2 parallel) | **157** | **83** | **126** | **169** |

- **Splash + DFlash2 inside LM Studio** is the best balance: about 2× the stock engine, works with LM Studio's model list,
  chat UI, vision and the Reasoning Effort selector.
- A standalone Splash server with `--kv-format nvfp4 --ple-memory off` was about 10–20% faster on the Studio, but LM Studio
  cannot pass those flags and you lose its UI and model management.
- On M1/M2, the community `splash-m1` port is the fastest (about 1.5× oMLX on code, 1.6× with 3 at once) and holds about 11 GB
  less VRAM, but runs as its own server outside LM Studio. Inside LM Studio, DFlash2 in oMLX beats MTP on code and thinking
  (about 10–15%) but not on prose; draft quantization, block size 4 vs 16 and `verify_mode` made no measurable difference.

## Reasoning effort

Set per request with `reasoning_effort` (`"none"`, `"low"`, `"high"`), or in LM Studio's Reasoning Effort dropdown.
LM Studio rejects `"off"`; use `"none"`. The default is **Low** on every Mac.

| Effort | Thinking (cyber code review) | Quality (Studio / M5 Max / M5 Pro) | Use for |
|---|---|---|---|
| `none` | 0 chars, 2–4 s | 0.92 / 0.88 / 0.95 | Clear-spec code, edits, log → JSON, summaries, Sigma/YARA rules, image description, tool calls |
| `low` (default) | 1.8–6.7K chars | 0.96 / 1.00 / 1.00 | Everyday default; best score per second |
| `high` | 17–23K chars, 2–3× the time | 0.97 / 1.00 / 1.00 | Hard debugging, architecture, security review, tricky algorithms, multi-step logic |

With reasoning `none`, misses were an LRU cache or swept-AABB solution failing unit tests and an XOR CTF flag miscopied after
a correct decode. For exact values (CTF, crypto) ask the model to compute in code.

## Sampling

| Parameter | Value | Evidence |
|---|---|---|
| temperature | **0.6** | 0.3 and 0.6 scored the same (0.955); 1.0 was worse (0.909) |
| top_p | **0.95** | 0.8 made no difference |
| top_k | **20** | Qwen default |
| min_p, repetition / presence penalty | off | 221 of 222 graded answers ended normally; one looped (see Known limits) |
| max_tokens | ≥ 16,000 for `high`, 4,000–8,000 for `none` | a lower cap cuts the answer (`finish_reason: "length"`) |

These are set in the model card (`configs/*/model.yaml`), so apps that send no sampling values get them automatically.

## Known limits

- **Korean (and other CJK) output** sometimes mixes in Chinese words (5 of 6 Korean answers in the probe). Ask explicitly
  for Hangul only and check the output.
- **Exact strings** (flags, keys, hashes) can be miscopied after correct reasoning; verify with code.
- **LM Studio's prompt cache** (`~/.lmstudio/.internal/prompt-cache`) is written by the oMLX engine and can grow large
  (47.7 GB on the Studio); Splash does not use it.
- **Rare repetition loop.** One of 222 answers (a Sigma rule at Low on the Studio) repeated one list line until the
  16,000-token cap. Keep a `max_tokens` cap; if loops show up in your use, try `presence_penalty: 0.5` or
  `repetition_penalty: 1.05` (not tested on this model here).
- **Sleep.** A Mac with a short sleep timer drops off the network; use the keep-awake LaunchAgent for servers.
