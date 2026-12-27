# API guide: Qwen4 Uncensored on LM Studio (Splash + DFlash2)

Every Mac serves the model through LM Studio's OpenAI-compatible API, using the **Splash (Metal) 1.9.3** engine
with DFlash2 speculative decoding. Replace `<host>:<port>` with your server (LM Studio → Developer → server port).

| Machine | Model ID | Card in LM Studio | Context / parallel |
|---|---|---|---|
| Mac Studio M5 Ultra 96 GB | `qwen4-35b-a3b-uncensored-oq8e-mtp` | `local/qwen4-35b-a3b-uncensored` | 1M / 3 |
| M5 Max 128GB | `qwen4-35b-a3b-uncensored-oq4e-mtp` | `local/qwen4-35b-a3b-uncensored-oq4e` | 200K / 2 |
| M5 Pro 48 GB | `qwen4-35b-a3b-uncensored-oq4e-mtp` | `local/qwen4-35b-a3b-uncensored-oq4e` | 200K / 2 |

## 1. Connection

| | |
|---|---|
| Base URL | `http://<host>:<port>/v1` |
| API key | not required unless you turned on LM Studio's API auth; send any string, e.g. `lm-studio` |
| Images | yes (OpenAI `image_url` blocks) |
| Defaults | reasoning **Low**; temperature 0.6, top_p 0.95, top_k 20 |

## 2. Reasoning levels

Set per request with `reasoning_effort`, or with the **Reasoning Effort** dropdown in LM Studio's chat.
LM Studio's endpoint accepts `none | low | high` for this model (`"off"` is rejected; use `"none"`).

| Value | Use for | Measured (cyber_review task, Mac Studio) |
|---|---|---|
| `"none"` | Code from a clear spec, edits, log → JSON, summaries, YAML/Sigma rules, image description, quick Q&A | 0 thinking chars, 6 s |
| not set = `"low"` | Default for every app; good middle ground | about 6K thinking chars, 18 s |
| `"high"` | Architecture and game design, hard debugging, security review, tricky algorithms, multi-step logic | about 23K thinking chars, 37 s |

Give the model room: `max_tokens` ≥ 16000 for `high`, 4000–8000 for `none`.
Hitting the cap cuts the answer off (`finish_reason: "length"`).

## 3. Examples

### curl
```bash
curl http://<host>:<port>/v1/chat/completions -H "Content-Type: application/json" -d '{
  "model": "qwen4-35b-a3b-uncensored-oq4e-mtp",
  "reasoning_effort": "high",
  "max_tokens": 16000,
  "messages": [{"role": "user", "content": "Review this auth flow for vulnerabilities: ..."}]
}'
```

### Python (`pip install openai`)
```python
from openai import OpenAI
client = OpenAI(base_url="http://<host>:<port>/v1", api_key="lm-studio")
MODEL = "qwen4-35b-a3b-uncensored-oq4e-mtp"

def ask(prompt, effort="none", max_tokens=8000):
    r = client.chat.completions.create(
        model=MODEL, reasoning_effort=effort, max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}])
    msg = r.choices[0].message
    return msg.content, getattr(msg, "reasoning_content", None)   # answer, thinking

answer, _ = ask("Write a Python LRU cache class.")                    # fast
answer, thinking = ask("Why does this deadlock? ...", "high", 16000)   # careful
```

### Streaming
```python
stream = client.chat.completions.create(model=MODEL, reasoning_effort="none", stream=True,
                                        messages=[{"role": "user", "content": "Write a platformer in JS"}])
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="", flush=True)
```

### Images
```python
import base64
img = base64.b64encode(open("screenshot.png", "rb").read()).decode()
r = client.chat.completions.create(
    model=MODEL, reasoning_effort="none", max_tokens=2000,
    messages=[{"role": "user", "content": [
        {"type": "text", "text": "What's wrong with this UI?"},
        {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{img}"}}]}])
```

## 4. Tool setup

| Tool | Setting |
|---|---|
| Cursor | Settings → Models → OpenAI API key `lm-studio`, override base URL `http://<host>:<port>/v1`, add the model ID |
| Cline / Roo | Provider "LM Studio" (or "OpenAI Compatible"), base URL as above, model ID, context window = the machine's context |
| opencode | provider `openai-compatible` with `baseURL: http://<host>:<port>/v1` and the model ID |

Tools that cannot send `reasoning_effort` run at the default, Low.

## 5. Tips

- **Structured output:** say "reply with ONLY a JSON object with keys …". Temperature 0.3 scored the same as 0.6; 1.0 was worse.
- **CTF / crypto / exact values:** ask the model to compute in code. It sometimes miscopies a value it decoded correctly.
- **Long chats:** resend earlier messages unchanged; the prompt cache makes the repeated part nearly free.
- **48 GB Macs:** 200K context with 2 parallel fits (a 188K-token prompt peaked at about 35 GB RAM). Close other heavy apps when running near full context.

## 6. Check what is running

```bash
~/.lmstudio/bin/lms ps                         # loaded model, context, parallel
pgrep -fl splash_engine                        # Splash engine; must show --draft .../Qwen4-35B-A3B-Dflash2
~/.lmstudio/bin/lms runtime ls | grep splash   # Splash 1.9.3 installed
bench/memstats.sh mymac now                    # RAM / GPU / swap / SSD cache snapshot
```

## 7. Troubleshooting

| Symptom | Check |
|---|---|
| "insufficient system resources" on load | LM Studio's memory guard. Set it to custom (about 44 GB on a 48 GB Mac) and lower the context. |
| Runs on oMLX instead of Splash | `pgrep -fl splash_engine` is empty → check the `splashV2Engine` flag in `~/.lmstudio/settings.json` and restart LM Studio from the menu bar. An LM Studio update may reset it. |
| Server unreachable after a minute | The Mac went to sleep. Load `configs/launchagents/local.lm-keepawake.plist`, or set Energy → "Prevent automatic sleeping". |
| `Invalid 'reasoning_effort' value: 'off'` | Use `"none"`. |
| Answer cut off | Raise `max_tokens`, or use `reasoning_effort: "none"`. |
