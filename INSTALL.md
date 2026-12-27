# Installation guide

How to set up **Qwen4-35B-A3B Uncensored** on LM Studio with the fastest engine your Mac supports, check that it works,
and run the same tests as this repo. Recommended values for each Mac are in [OPTIMAL_SETTINGS.md](OPTIMAL_SETTINGS.md);
the API is described in [GUIDE.md](GUIDE.md).

| Your Mac | Engine to use | Part |
|---|---|---|
| Apple **M3 or newer** (M3/M4/M5 Pro, Max, Ultra) with 48 GB or more | LM Studio **Splash 1.9.3 + DFlash2** (about 2× the stock engine) | [A](#a-m3-or-newer-splash--dflash2) |
| Apple **M1 or M2** with 48 GB or more | the community **splash-m1** port + DFlash2 (fastest), or LM Studio **oMLX + DFlash2** | [B](#b-m1-or-m2-splash-m1-or-omlx--dflash2) |
| Less than 48 GB | not supported: the smallest build (oQ4e) is 33 GB on disk and about 36 GB in memory | – |

What you need:
- macOS 27, LM Studio 0.4.x installed and opened once (this creates `~/.lmstudio/bin/lms`).
- Disk: about 36 GB for the oQ4e build or 59 GB for oQ8e (model + 0.75 GB draft + Splash engine).
- For the tests: Python 3 with `pip install -r requirements.txt` (PyYAML; yara-python is optional).

---

## A. M3 or newer: Splash + DFlash2

### A1. Quick install (script)

Quit LM Studio first (menu bar → LM Studio → Quit), then from this repo:

```bash
scripts/install-splash.sh --dry-run          # show every step, change nothing
scripts/install-splash.sh --download         # download missing model/draft, install, load
scripts/install-splash.sh --autostart        # same, plus load-at-login and keep-awake (for servers)
```

The script picks the model and settings from your Mac's memory (96 GB+: oQ8e, 1M context, 3 parallel; 48–95 GB: oQ4e,
200K context, 2 parallel). Override with `--model oq8e|oq4e --context N --parallel N --port N`; add `--bind 0.0.0.0`
to serve other machines on your network. It backs up `~/.lmstudio/settings.json` before changing it.

Then check it:

```bash
BASE_URL=http://localhost:1234/v1 MODEL=qwen4-35b-a3b-uncensored-oq4e-mtp scripts/check.sh
```

Expected: `6 passed, 0 failed` (API up, model listed, Splash running, DFlash2 draft attached, an answer, reasoning effort honoured).

### A2. Manual install (what the script does)

1. **Download the model and the draft** into `~/.lmstudio/models/` (LM Studio search, or the CLI):
   ```bash
   ~/.lmstudio/bin/lms get https://huggingface.co/bulletshimeji/Qwen4-35B-A3B-Uncensored-oQ4e-mtp -y   # or ...-oQ8e-mtp on 96 GB+
   ~/.lmstudio/bin/lms get https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2 -y                    # 0.75 GB draft
   ```
2. **Install the Splash engine:** `~/.lmstudio/bin/lms runtime get splash -y` (installs Splash 1.9.3).
3. **Turn on the experiment flag** with LM Studio quit:
   ```bash
   cp ~/.lmstudio/settings.json ~/.lmstudio/settings.json.bak
   # current LM Studio keeps it under "developer"; on older builds without a "developer" section use the top-level key:
   plutil -replace developer.experimentFlags -json '["splashV2Engine"]' ~/.lmstudio/settings.json \
     || plutil -replace experimentFlags -json '["splashV2Engine"]' ~/.lmstudio/settings.json
   ```
   Check: `grep -A2 experimentFlags ~/.lmstudio/settings.json` shows `splashV2Engine`. (`plutil -extract experimentFlags` at the
   top level will report "no value" on current builds; that is expected.)
   On a 48–64 GB Mac also relax the memory guard, or LM Studio refuses the 35 GB model ("insufficient system resources"):
   ```bash
   plutil -replace modelLoadingGuardrails -json '{"mode":"custom","customThresholdBytes":47244640256,"alwaysAllowLoadAnyway":false}' ~/.lmstudio/settings.json
   ```
4. **Install the model card** (attaches the DFlash2 draft to Splash, adds the Reasoning Effort selector with Low as default,
   sets temperature 0.6 / top_p 0.95 / top_k 20):
   ```bash
   CARD=qwen4-35b-a3b-uncensored-oq4e        # oQ8e: CARD=qwen4-35b-a3b-uncensored and configs/oq8e-studio
   mkdir -p ~/.lmstudio/hub/models/local/$CARD
   cp configs/oq4e/model.yaml configs/oq4e/manifest.json ~/.lmstudio/hub/models/local/$CARD/
   ```
5. **Load settings** (context and parallel requests):
   ```bash
   mkdir -p ~/.lmstudio/.internal/user-concrete-model-default-config/local
   cp configs/oq4e/load-config-m5pro-48gb.json ~/.lmstudio/.internal/user-concrete-model-default-config/local/$CARD.json
   ```
   Files: `configs/oq4e/load-config-m5pro-48gb.json` and `load-config-m5max-128gb.json` (200K, 2 parallel),
   `configs/oq8e-studio/load-config.json` (1M, 3 parallel).
6. **Open LM Studio, start the server and load:**
   ```bash
   open -a "LM Studio"
   ~/.lmstudio/bin/lms server start --port 1234            # add --bind 0.0.0.0 for network access
   ~/.lmstudio/bin/lms load local/$CARD --identifier qwen4-35b-a3b-uncensored-oq4e-mtp -y
   ```
7. **Verify** with `scripts/check.sh` (above), or by hand: `pgrep -fl splash_engine` must show `--draft .../Qwen4-35B-A3B-Dflash2`.
8. **Optional, for an always-on server** (`configs/launchagents/`):
   - `local.lm-autoload.plist` + `autoload.sh` load the model at login (edit `MODEL`, `CARD` and the port in `autoload.sh`,
     and replace `/Users/YOU` in the plist).
   - `local.lm-keepawake.plist` runs `caffeinate -i -s`, so a Mac with a short sleep timer stays reachable.
   ```bash
   cp configs/launchagents/*.plist ~/Library/LaunchAgents/
   launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.lm-keepawake.plist
   launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.lm-autoload.plist
   ```

### A3. Undo

```bash
~/.lmstudio/bin/lms unload --all
cp ~/.lmstudio/settings.json.bak ~/.lmstudio/settings.json        # with LM Studio quit
rm -r ~/.lmstudio/hub/models/local/qwen4-35b-a3b-uncensored-oq4e
launchctl bootout gui/$(id -u)/local.lm-autoload; launchctl bootout gui/$(id -u)/local.lm-keepawake
```

---

## B. M1 or M2: splash-m1 or oMLX + DFlash2

Upstream Splash stops with "Splash needs Apple GPU family 9 or newer (M3 or later)". Two options, measured on a Mac Studio
M2 Max 64 GB (details in [M2-MAX.md](M2-MAX.md)):

| Engine | Code | Prose | Think | 3 parallel | VRAM idle | Works inside LM Studio |
|---|---:|---:|---:|---:|---:|---|
| **splash-m1 1.9.2-m1 + DFlash2** (unofficial port, [paperniuk/splash](https://github.com/paperniuk/splash)) | **157** | 83 | **126** | **169** | **24 GB** | no (its own OpenAI-compatible server) |
| LM Studio oMLX + DFlash2 + model card | 110 | 75 | 96 | 100 | 33–35 GB | yes |

### B1. splash-m1 (fastest)

1. Install the port (the installer checks the archive's SHA-256 and installs under `~/Library/Application Support/Splash-M1`):
   ```bash
   curl -fsSL https://github.com/paperniuk/splash/releases/download/1.9.2-m1/install-m1.sh | SPLASH_BIN_DIR=$HOME/.local/bin sh
   ```
   It is a third-party build: read the script before running it.
2. Download the model and draft (`lms get <Hugging Face URL> -y`): `dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp` (or the
   bulletshimeji oQ4e build) and `incoai/Qwen4-35B-A3B-DFlash2`.
3. The oQ4e folder ships only a tiktoken tokenizer, which Splash does not load. Add the standard tokenizer to the Hugging Face cache:
   ```bash
   hf download Qwen/Qwen4-35B-A3B --revision c93e56b88723044caa5fb44d752795e41f7a0cc8 --include "tokenizer-compat/*"
   ```
4. Unload the model from LM Studio (two 35 GB copies do not fit in 64 GB), then serve:
   ```bash
   splash-m1 serve --model dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp \
     --model-dir ~/.lmstudio/models/dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp \
     --draft-model ~/.lmstudio/models/incoai/Qwen4-35B-A3B-DFlash2 \
     --host 127.0.0.1 --port 8000 --api-key <your key> --max-context 200K --max-concurrent-requests 2
   ```
   Ready in about 30 s; it picks int8 KV cache and bf16 activations on M1/M2 by itself. Point apps at `http://localhost:8000/v1`
   with the key. Use `--host 0.0.0.0` only on a trusted network, and always with an API key.

### B2. LM Studio oMLX + DFlash2


1. Download `dsif2012/Qwen4-35B-A3B-Uncensored-oQ4e-mtp` (or the bulletshimeji oQ4e build) and the draft
   `incoai/Qwen4-35B-A3B-DFlash2` with `lms get <Hugging Face URL> -y`.
2. Select the oMLX runtime: `lms runtime select omlx-mac-arm64-apple-metal-advsimd@0.12.0` (about 2× the mlx-llm engine).
3. In the LM Studio app, open the model's load settings, turn on **DFlash** speculative decoding, pick
   `incoai/Qwen4-35B-A3B-DFlash2` as the draft, set the context to 200K and 2 parallel, and load (400K also loads, but
   long prompts are refused well before 400K on 64 GB). This must be done in the UI:
   `--speculative-draft-simple` on the CLI is ignored by oMLX. LM Studio remembers the choice.
4. Later loads: `lms load qwen4-35b-a3b-uncensored-oq4e-mtp --identifier qwen4-35b-a3b-uncensored-oq4e-mtp -c 200000 --parallel 2 -y`
   (no speculative flags, so the saved DFlash setting is used).
5. Check: `~/.lmstudio/server-logs/` shows `DFlash drafter attached to engine ... kind=dflash2`.
   `scripts/check.sh` works too (the Splash checks will fail on M1/M2; that is expected).

Without a model card, LM Studio cannot pass `reasoning_effort`. Copy `configs/oq4e/` as in A2 step 4 (change the `base`
key to the repo you downloaded) to get the Reasoning Effort selector.

---

## C. Run the tests

```bash
pip install -r requirements.txt

# everything: vision, reasoning levels, speed, long context, 66 graded answers (about 15-40 min)
BASE_URL=http://<host>:<port>/v1 MODEL=<model id from /v1/models> LABEL=<results folder> ./validate.sh "<config name>"

# one part: speed | quality | reasoning | vision | longctx
BASE_URL=... MODEL=... LABEL=... ./validate.sh "<config name>" speed

# extra probes: YARA (compiled with yara-python), Korean without Chinese characters, tool calling, reverse engineering
BASE_URL=... MODEL=... LABEL=... python3 bench/extra.py

# memory and disk snapshots (run on the Mac, or pipe over ssh: ssh host 'bash -s -- <label> <phase>' < bench/memstats.sh)
bench/memstats.sh <label> idle-loaded >> results/<label>/memory.jsonl
bench/storage.sh  <label>             >> results/<label>/storage.jsonl

# rebuild the reports
python3 bench/cases.py && python3 bench/summarize.py && python3 bench/transcripts.py \
  && python3 bench/cyber_report.py && python3 bench/extra_report.py && python3 bench/mask_ips.py
```

| Script | What it does |
|---|---|
| `scripts/install-splash.sh` | Installs and loads the model on Splash + DFlash2 (part A) |
| `scripts/check.sh` | 1-minute health check of an installed server |
| `validate.sh` | Runs the full test set against one server |
| `bench/quality.py` | 11 graded tasks (code, game logic, cyber, puzzle) × off/low/high × 2 runs |
| `bench/speed.py` | Code / prose / thinking / 3-parallel tokens per second |
| `bench/reasoning.py` | Checks that reasoning effort changes the amount of thinking |
| `bench/vision.py` | Sends a generated image and checks the answer |
| `bench/longctx.py` | 188K-token haystack with one hidden fact |
| `bench/extra.py` | YARA, Korean, tool-calling and reverse-engineering probes |
| `bench/memstats.sh`, `bench/storage.sh` | RAM / VRAM / swap and disk snapshots |
| `bench/cases.py`, `bench/rescore.py` | Per-test-case results; re-grade stored answers without new model calls |
| `bench/summarize.py`, `transcripts.py`, `cyber_report.py`, `extra_report.py` | Build `results/SUMMARY.md` and the readable pages |
| `bench/mask_ips.py` | Replaces IP addresses in published files with labels |

---

## Troubleshooting

| Symptom | Fix |
|---|---|
| `Splash needs Apple GPU family 9 or newer` | M1/M2: use part B (splash-m1 port or oMLX). |
| `oMLX prefill memory guard rejected this prompt` (M1/M2, long prompts) | Not enough free RAM for prompt + KV cache. Close memory-heavy apps (e.g. lower Docker Desktop's memory limit), or use splash-m1, which needs about 11 GB less. |
| splash-m1: `holds only a tiktoken tokenizer` | Run B1 step 3. |
| Model loads on oMLX instead of Splash (`pgrep -fl splash_engine` is empty) | The `splashV2Engine` flag is missing (an LM Studio update can reset it). It lives under `developer.experimentFlags` in current builds; set it with LM Studio quit (A2 step 3) and reopen. |
| No `--draft` on the Splash process | The model card is not installed, or was loaded by its plain name. Load `local/<card>` (A2 step 6). |
| "insufficient system resources" / memory guard | Set the custom guard (A2 step 3) and keep context at 200K on 48 GB. |
| `does not fit under the dynamic memory ceiling` | Another copy of the model is loaded (another app or server). `lms unload --all`, stop the other process. |
| `Invalid 'reasoning_effort' value: 'off'` | Use `"none"`; LM Studio accepts none / low / high for this model. |
| Reasoning effort ignored | The model has no card with `customFields`; install one (A2 step 4). |
| Server unreachable after a minute | The Mac went to sleep: load `local.lm-keepawake.plist` or set Energy → prevent sleep. |
| A Python or `python3` command opens an "install developer tools" window | The Mac has no Command Line Tools. `scripts/check.sh` and `bench/*.sh` need no Python; for the tests install Python 3 or the tools. |
| `~/.lmstudio/.internal/prompt-cache` is very large | Written by the oMLX engine; Splash does not use it. Safe to delete with LM Studio quit. |
