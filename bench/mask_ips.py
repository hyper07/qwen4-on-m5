"""Replace every IPv4 address (and credential-looking test literals) in the published files with a placeholder.

usage: python3 bench/mask_ips.py
Known test-data addresses get role labels so the log-forensics task stays readable; any other address
(including example subnets written by the models) becomes <IP>. CIDR suffixes are kept (<IP>/24).
Graders compare against the same placeholders, so re-grading masked results gives the same scores.
"""
import glob, hashlib, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# role labels for the three test-log addresses, keyed by SHA-256 prefix so the addresses are not written here
ROLES = {"eb4b2dd34d5ba9af": "<ATTACKER_IP>", "3696668f6f827407": "<OTHER_ATTACKER_IP>", "344a258f3ceea4c2": "<INTERNAL_IP>"}
IPV4 = re.compile(r"(?<![\d.])(?:25[0-5]|2[0-4]\d|1?\d?\d)(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}(?![\d.]*\d)")
SKIP = {os.path.abspath(__file__)}


KEEP = {"0.0.0.0", "127.0.0.1"}  # bind-all and localhost: not identifying, and needed by the scripts and docs


# credential-looking literals from the synthetic test app (bench/tasks.py), replaced so nothing in the repo looks like a secret
LITERALS = [(re.compile(r"s3cr3t-[a-z]+-key-\d{4}"), "<FAKE_SECRET>")]


def mask(text):
    for rx, repl in LITERALS:
        text = rx.sub(repl, text)
    return IPV4.sub(lambda m: m.group(0) if m.group(0) in KEEP else
                    ROLES.get(hashlib.sha256(m.group(0).encode()).hexdigest()[:16], "<IP>"), text)


files = [p for pat in ("results/**/*.jsonl", "results/**/*.md", "*.md", "bench/*.py", "configs/**/*")
         for p in glob.glob(os.path.join(ROOT, pat), recursive=True) if os.path.isfile(p)]
total = 0
for p in sorted(set(files)):
    if os.path.abspath(p) in SKIP or p.endswith(".png"):
        continue
    s = open(p, encoding="utf-8").read()
    n = len([x for x in IPV4.findall(s) if x not in KEEP]) + sum(len(rx.findall(s)) for rx, _ in LITERALS)
    if n:
        open(p, "w", encoding="utf-8").write(mask(s))
        total += n
        print("%5d  %s" % (n, os.path.relpath(p, ROOT)))
print("masked", total, "addresses")
