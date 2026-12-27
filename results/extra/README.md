# Extra probes: YARA, Korean, tool calling, reverse engineering

Run on the Mac Studio M5 Ultra (LM Studio Splash 1.9.3 + DFlash2), 2 runs per effort level. Sampling: temperature 0.6, top_p 0.95, top_k 20.

| Probe | Mac Studio M5 Ultra · Uncensored oQ8e<br>off / low / high |
|---|---|
| [YARA rule for a ransomware sample](yara_rule.md) | 0.93 / 0.93 / 1.00 |
| [Korean answer without Chinese characters](korean_no_han.md) | 0.67 / 0.83 / 0.67 |
| [Tool calling (SOC triage)](tool_call.md) | 1.00 / 1.00 / 1.00 |
| [Reverse engineering x86-64](reverse_asm.md) | 1.00 / 1.00 / 1.00 |
| **All probes** | **0.90 / 0.94 / 0.92** |
| Empty answers (no text, no tool call) | 0 / 0 / 0 |

