"""Vision check: send a generated PNG (red circle left, blue square right) and ask what is in it.

usage: python3 bench/vision.py      -> results/<LABEL>/vision.jsonl, pass if answer names both shapes
"""
import base64, os, struct, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C


def make_png(w=256, h=128):
    rows = []
    for y in range(h):
        row = bytearray([0])
        for x in range(w):
            if (x - 64) ** 2 + (y - 64) ** 2 < 40 ** 2:
                row += bytes((220, 30, 30))      # red circle
            elif 152 <= x < 232 and 24 <= y < 104:
                row += bytes((30, 60, 220))      # blue square
            else:
                row += bytes((255, 255, 255))
        rows.append(bytes(row))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(b"".join(rows))) + chunk(b"IEND", b""))


png = make_png()
open(os.path.join(C.OUT, "vision_input.png"), "wb").write(png)
question = "What shapes and colors are in this image? Answer in one short sentence."
msg = [{"role": "user", "content": [
    {"type": "text", "text": question},
    {"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(png).decode()}}]}]
r = C.chat(msg, max_tokens=4000, effort=os.environ.get("NO_THINK_EFFORT", "off"))  # models without "off": e.g. NO_THINK_EFFORT=low
ans = r.get("content", "").lower()
ok = "error" not in r and "red" in ans and "circle" in ans and "blue" in ans and "square" in ans
r["request"]["messages"][0]["content"][1]["image_url"]["url"] = "vision_input.png (data URL omitted)"
C.write("vision.jsonl", dict(label=C.LABEL, model=C.MODEL, prompt=question, image="vision_input.png", passed=ok, **r))
print("vision:", "PASS" if ok else "FAIL", "-", (r.get("content") or r.get("error", ""))[:200])
