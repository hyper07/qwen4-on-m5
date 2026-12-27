"""Shared HTTP client for the OpenAI-compatible LM Studio server.

Settings come from environment variables so no host or key is hard-coded:
  BASE_URL  e.g. http://localhost:1234/v1   (required)
  MODEL     model identifier as shown by GET /v1/models (required)
  API_KEY   optional; sent as a Bearer token when set
  LABEL     name of the results folder, e.g. studio-m5-ultra (required)
"""
import json, os, time, urllib.request, urllib.error

BASE_URL = os.environ["BASE_URL"].rstrip("/")
MODEL = os.environ["MODEL"]
API_KEY = os.environ.get("API_KEY", "")
LABEL = os.environ["LABEL"]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", LABEL)
SAMPLING = {"temperature": 0.6, "top_p": 0.95, "top_k": 20}  # Qwen4 defaults
if os.environ.get("SAMPLING_JSON"):  # e.g. SAMPLING_JSON='{"temperature":1.0,"top_p":0.95,"top_k":64}' for another model
    SAMPLING.update(json.loads(os.environ["SAMPLING_JSON"]))
os.makedirs(OUT, exist_ok=True)


def headers():
    h = {"Content-Type": "application/json"}
    if API_KEY:
        h["Authorization"] = "Bearer " + API_KEY
    return h


def chat(messages, max_tokens=16000, temperature=None, top_p=None, top_k=None, effort=None, timeout=1800,
         repetition_penalty=None, presence_penalty=None, tools=None):
    """One non-streaming chat call. effort: None (server default), 'off', 'low', 'high'."""
    S = SAMPLING
    body = {"model": MODEL, "messages": messages, "max_tokens": max_tokens,
            "temperature": S["temperature"] if temperature is None else temperature,
            "top_p": S["top_p"] if top_p is None else top_p, "top_k": S["top_k"] if top_k is None else top_k}
    for k, v in (("repetition_penalty", repetition_penalty if repetition_penalty is not None else S.get("repetition_penalty")),
                 ("presence_penalty", presence_penalty if presence_penalty is not None else S.get("presence_penalty"))):
        if v is not None:
            body[k] = v
    if tools:
        body["tools"] = tools
    if effort:
        # LM Studio's OpenAI endpoint accepts none|minimal|low|medium|high|xhigh and maps it to the card's options
        body["reasoning_effort"] = "none" if effort == "off" else effort
        body["chat_template_kwargs"] = {"reasoning_effort": effort}  # other OpenAI-compatible servers
    t = time.time()
    req = urllib.request.Request(BASE_URL + "/chat/completions", json.dumps(body).encode(), headers())
    try:
        r = json.load(urllib.request.urlopen(req, timeout=timeout))
    except urllib.error.HTTPError as e:
        return {"request": body, "error": e.read().decode()[:500], "elapsed": round(time.time() - t, 2)}
    el = time.time() - t
    m = r["choices"][0]["message"]
    u = r.get("usage", {})
    n = u.get("completion_tokens") or 0
    return {"request": body, "tool_calls": m.get("tool_calls"),
            "reasoning": m.get("reasoning_content") or m.get("reasoning") or "",
            "content": m.get("content") or "",
            "finish_reason": r["choices"][0].get("finish_reason"),
            "prompt_tokens": u.get("prompt_tokens"), "completion_tokens": n,
            "elapsed": round(el, 2), "tok_per_s": round(n / el, 1) if el else None,
            "stats": r.get("stats")}


def write(name, rec):
    with open(os.path.join(OUT, name), "a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
