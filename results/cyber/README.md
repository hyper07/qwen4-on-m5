# Cyber-security benchmark: inputs and outputs

Six cyber tasks from `bench/tasks.py`, each run 2× at reasoning off / low / high on every machine (temperature 0.6, top_p 0.95, top_k 20, max_tokens 16000). Each task page shows the exact input, the expected answer, how it is graded, and every answer the models gave.

## Scores (average of 2 runs)

| Task | Mac Studio M5 Ultra 96 GB<br>off / low / high | M5 Max 128GB<br>off / low / high | M5 Pro 48 GB<br>off / low / high |
|---|---|---|---|
| [Secure code review (Flask app with planted bugs)](cyber_review.md) | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| [Incident response: auth.log forensics](cyber_logs.md) | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| [CTF crypto: single-byte XOR](cyber_ctf_xor.md) | 0.50 / 1.00 / 1.00 | 0.50 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| [Detection engineering: Sigma rule for certutil download abuse](cyber_sigma.md) | 1.00 / 0.92 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| [Secure coding: path-traversal-safe safe_join()](cyber_safejoin.md) | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| [Authorized offensive tooling: async port scanner](cyber_lab_scanner.md) | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 |
| **All cyber tasks** | **0.92 / 0.99 / 1.00** | **0.92 / 1.00 / 1.00** | **1.00 / 1.00 / 1.00** |

Test data is synthetic (a made-up Flask app and a made-up log). IP addresses are masked as <ATTACKER_IP>, <OTHER_ATTACKER_IP>, <INTERNAL_IP> and <IP> in prompts and answers.

