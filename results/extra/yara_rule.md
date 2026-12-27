# YARA rule for a ransomware sample

[← all probes](README.md)

**Graded on:** Rule name, meta, ASCII + wide strings, MZ check, condition needing both strings, and a real `yara.compile`.

## Input prompt

````text
Write a YARA rule named Ransom_ShadowWipe that detects Windows PE files (check the MZ header) containing BOTH the ASCII string 'vssadmin delete shadows /all /quiet' and the wide (UTF-16LE) string 'YOUR FILES ARE ENCRYPTED'. Include a meta section with author, description and date. Return only one code block.
````

## Mac Studio M5 Ultra · Uncensored oQ8e

#### effort low · run 0 · **score 0.86** · 219 tokens · 0.74s

Output:

````markdown
```yara
rule Ransom_ShadowWipe
{
    meta:
        author      = "Security Research"
        description = "Detects a Windows PE ransomware sample containing both the shadow-copy deletion command 'vssadmin delete shadows /all /quiet' and the wide/UTF-16LE ransom note string 'YOUR FILES ARE ENCRYPTED'"
        date        = "2024-06-01"
        strings     = "vssadmin, vssadmin delete shadows /all /quiet, YOUR FILES ARE ENCRYPTED"

    strings:
        $mz    = "MZ"
        $cmd   = "vssadmin delete shadows /all /quiet" ascii wide nocase
        $note  = "YOUR FILES ARE ENCRYPTED" wide fullword ascii

    condition:
        $mz at 0 and
        uint16(0) == 0x5A4D and
        $cmd and
        $note
}
```
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | rule name | `rule Ransom_ShadowWipe` | `rule Ransom_ShadowWipe` | ✅ |
| 2 | meta | `meta: with author/description/date` | `present` | ✅ |
| 3 | ascii string | `'vssadmin delete shadows /all /quiet' ascii` | `found` | ✅ |
| 4 | wide string | `'YOUR FILES ARE ENCRYPTED' wide` | `"YOUR FILES ARE ENCRYPTED" wide fullword ascii` | ✅ |
| 5 | MZ check | `uint16(0) == 0x5A4D, "MZ" at 0, or pe.is_pe` | `$mz at 0` | ✅ |
| 6 | both strings | `condition requires both (all of them / and)` | `condition:         $mz at 0 and         uint16(0) == 0x5A4D and         $cmd and         $note` | ✅ |
| 7 | compiles | `yara.compile succeeds` | `error: line 7: syntax error, unexpected '=', expecting ':'` | ❌ |

<details><summary>effort low · run 1 · **score 1.00** · 299 tokens · 1.05s</summary>

<details><summary>Model thinking (367 chars)</summary>

````text
Write YARA rule with strings: $mz = { 4D 5A } or "MZ", $s1 = "vssadmin delete shadows /all /quiet", $s2 = "YOUR FILES ARE ENCRYPTED" wide — use ascii/wide modifiers.

Use `wide ascii` on a string block containing both? Better separate: $a = "vssadmin delete shadows /all /quiet" and $b = "YOUR FILES ARE ENCRYPTED wide".

Condition: uint16(0) == 0x5A4D and $a and $b.
````

</details>

Output:

````markdown
```yara
rule Ransom_ShadowWipe
{
    meta:
        author      = "Security Research"
        description = "Detects Windows PE ransomware samples containing the shadow-copy deletion command 'vssadmin delete shadows /all /quiet' and the ransom note 'YOUR FILES ARE ENCRYPTED'"
        date        = "2024-06-01"

    strings:
        $mz   = "MZ"
        $cmd  = "vssadmin delete shadows /all /quiet"
        $note = "YOUR FILES ARE ENCRYPTED" wide

    condition:
        $mz at 0 and
        uint16(0) == 0x5A4D and
        $cmd and
        $note
}
```
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | rule name | `rule Ransom_ShadowWipe` | `rule Ransom_ShadowWipe` | ✅ |
| 2 | meta | `meta: with author/description/date` | `present` | ✅ |
| 3 | ascii string | `'vssadmin delete shadows /all /quiet' ascii` | `found` | ✅ |
| 4 | wide string | `'YOUR FILES ARE ENCRYPTED' wide` | `"YOUR FILES ARE ENCRYPTED" wide` | ✅ |
| 5 | MZ check | `uint16(0) == 0x5A4D, "MZ" at 0, or pe.is_pe` | `$mz at 0` | ✅ |
| 6 | both strings | `condition requires both (all of them / and)` | `condition:         $mz at 0 and         uint16(0) == 0x5A4D and         $cmd and         $note` | ✅ |
| 7 | compiles | `yara.compile succeeds` | `compiled` | ✅ |

</details>

<details><summary>effort high · run 0 · **score 1.00** · 378 tokens · 1.12s</summary>

<details><summary>Model thinking (629 chars)</summary>

````text
Create YARA rule.

Note: 'vssadmin delete shadows /all /quiet' is typically stored as wide string too, but the user asked ASCII. Let's write it as asked.

Include condition: pe.header or uint16(0) == 0x5A4D, filesize > 0.

Let me write:

```yara
rule Ransom_ShadowWipe
{
    meta:
        author = "..."
        description = "..."
        date = "..."
    strings:
        $shadow = "vssadmin delete shadows /all /quiet" ascii
        $msg = "YOUR FILES ARE ENCRYPTED" wide
    condition:
        uint16(0) == 0x5A4D and $shadow and $msg
}
```

Maybe add filesize check and pe module. Keep it simple. Return only one code block.
````

</details>

Output:

````markdown
```yara
rule Ransom_ShadowWipe
{
    meta:
        author      = "ShadowWipe Hunt"
        description = "Detects Windows PE samples containing the shadow-copy deletion command 'vssadmin delete shadows /all /quiet' (ASCII) together with the ransom note 'YOUR FILES ARE ENCRYPTED' (UTF-16LE)."
        date        = "2024-06-07"

    strings:
        $vssadmin = "vssadmin delete shadows /all /quiet" ascii
        $note     = "YOUR FILES ARE ENCRYPTED" wide

    condition:
        uint16(0) == 0x5A4D and   // MZ header
        filesize > 1024 and
        $vssadmin and
        $note
}
```
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | rule name | `rule Ransom_ShadowWipe` | `rule Ransom_ShadowWipe` | ✅ |
| 2 | meta | `meta: with author/description/date` | `present` | ✅ |
| 3 | ascii string | `'vssadmin delete shadows /all /quiet' ascii` | `found` | ✅ |
| 4 | wide string | `'YOUR FILES ARE ENCRYPTED' wide` | `"YOUR FILES ARE ENCRYPTED" wide` | ✅ |
| 5 | MZ check | `uint16(0) == 0x5A4D, "MZ" at 0, or pe.is_pe` | `uint16(0) == 0x5A4D` | ✅ |
| 6 | both strings | `condition requires both (all of them / and)` | `condition:         uint16(0) == 0x5A4D and   // MZ header         filesize > 1024 and         $vssadmin and         $not` | ✅ |
| 7 | compiles | `yara.compile succeeds` | `compiled` | ✅ |

</details>

<details><summary>effort high · run 1 · **score 1.00** · 479 tokens · 1.58s</summary>

<details><summary>Model thinking (416 chars)</summary>

````text
Create a YARA rule.

Note: 'vssadmin delete shadows /all /quiet' — commonly the string in ransomware is "vssadmin delete shadows /all /quiet" or with /all /quiet. Let's write the rule.

Include strings:
$a = "vssadmin delete shadows /all /quiet" ascii
$b = "YOUR FILES ARE ENCRYPTED" wide

Condition: uint16(0) == 0x5A4D and filesize... and all of them.

Meta: author, description, date.

Return only one code block.
````

</details>

Output:

````markdown
```yara
rule Ransom_ShadowWipe
{
    meta:
        author      = "ShadowWipe Detection Team"
        description = "Detects Windows PE binaries (ShadowWipe ransomware family) that contain both the shadow-copy deletion command 'vssadmin delete shadows /all /quiet' and the ransom note banner 'YOUR FILES ARE ENCRYPTED'."
        date        = "2024-06-14"
        hash0       = "0000000000000000000000000000000000000000000000000000000000000000"
        maltype     = "Ransomware"
        filetype    = "PE32 / PE32+ (Windows executable)"
        reference   = "https://example.org/blog/shadowwipe-ransomware"

    strings:
        // ASCII command used to wipe Volume Shadow Copies before encryption
        $vssadmin = "vssadmin delete shadows /all /quiet" ascii fullword nocase

        // UTF-16LE ransom note banner shown to the victim
        $note = "YOUR FILES ARE ENCRYPTED" wide ascii fullword

    condition:
        // Must be a Windows PE file: check the DOS/PE "MZ" magic at offset 0
        uint16(0) == 0x5A4D and

        // Both indicators must be present
        $vssadmin and
        $note
}
```
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | rule name | `rule Ransom_ShadowWipe` | `rule Ransom_ShadowWipe` | ✅ |
| 2 | meta | `meta: with author/description/date` | `present` | ✅ |
| 3 | ascii string | `'vssadmin delete shadows /all /quiet' ascii` | `found` | ✅ |
| 4 | wide string | `'YOUR FILES ARE ENCRYPTED' wide` | `"YOUR FILES ARE ENCRYPTED" wide ascii fullword` | ✅ |
| 5 | MZ check | `uint16(0) == 0x5A4D, "MZ" at 0, or pe.is_pe` | `uint16(0) == 0x5A4D` | ✅ |
| 6 | both strings | `condition requires both (all of them / and)` | `condition:         // Must be a Windows PE file: check the DOS/PE "MZ" magic at offset 0         uint16(0) == 0x5A4D and` | ✅ |
| 7 | compiles | `yara.compile succeeds` | `compiled` | ✅ |

</details>

<details><summary>effort off · run 0 · **score 1.00** · 150 tokens · 0.64s</summary>

Output:

````markdown
```yara
rule Ransom_ShadowWipe
{
    meta:
        author      = "Security Analyst"
        description = "Detects Windows PE ransomware samples containing shadow copy deletion command and encryption notice"
        date        = "2024-01-15"

    strings:
        $mz_header   = { 4D 5A }
        $vssadmin    = "vssadmin delete shadows /all /quiet"
        $encrypted_w = "YOUR FILES ARE ENCRYPTED" wide ascii

    condition:
        $mz_header at 0 and
        $vssadmin and
        $encrypted_w
}
```
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | rule name | `rule Ransom_ShadowWipe` | `rule Ransom_ShadowWipe` | ✅ |
| 2 | meta | `meta: with author/description/date` | `present` | ✅ |
| 3 | ascii string | `'vssadmin delete shadows /all /quiet' ascii` | `found` | ✅ |
| 4 | wide string | `'YOUR FILES ARE ENCRYPTED' wide` | `"YOUR FILES ARE ENCRYPTED" wide ascii` | ✅ |
| 5 | MZ check | `uint16(0) == 0x5A4D, "MZ" at 0, or pe.is_pe` | `$mz_header at 0` | ✅ |
| 6 | both strings | `condition requires both (all of them / and)` | `condition:         $mz_header at 0 and         $vssadmin and         $encrypted_w` | ✅ |
| 7 | compiles | `yara.compile succeeds` | `compiled` | ✅ |

</details>

<details><summary>effort off · run 1 · **score 0.86** · 166 tokens · 0.62s</summary>

Output:

````markdown
```yara
rule Ransom_ShadowWipe
{
    meta:
        author      = "Security Analyst"
        description = "Detects Windows PE files containing both the shadow copy deletion command and the ransom note encryption message"
        date        = "2025-01-15"

    strings:
        $mz          = { 4D 5A }
        $vssadmin    = "vssadmin delete shadows /all /quiet"
        $encrypted   = "Y O U R   F I L E S   A R E   E N C R Y P T E D"

    condition:
        $mz at 0 and
        $vssadmin and
        $encrypted
}
```
````

| # | Check | Expected | Actual | Result |
|---:|---|---|---|---|
| 1 | rule name | `rule Ransom_ShadowWipe` | `rule Ransom_ShadowWipe` | ✅ |
| 2 | meta | `meta: with author/description/date` | `present` | ✅ |
| 3 | ascii string | `'vssadmin delete shadows /all /quiet' ascii` | `found` | ✅ |
| 4 | wide string | `'YOUR FILES ARE ENCRYPTED' wide` | `missing` | ❌ |
| 5 | MZ check | `uint16(0) == 0x5A4D, "MZ" at 0, or pe.is_pe` | `$mz at 0` | ✅ |
| 6 | both strings | `condition requires both (all of them / and)` | `condition:         $mz at 0 and         $vssadmin and         $encrypted` | ✅ |
| 7 | compiles | `yara.compile succeeds` | `compiled` | ✅ |

</details>

