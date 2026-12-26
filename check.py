#!/usr/bin/env python3
"""Checks that every preset can be read, won't clip and is listed in the README, and writes INDEX.md."""
import cmath, math, pathlib, re, sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).parent
FILTER = re.compile(r"Filter \d+: ON (PK|LSC|HSC) Fc ([\d.]+) Hz Gain (-?[\d.]+) dB Q ([\d.]+)$")

def gain(kind, fc, db, q, f, fs=48000):  # RBJ cookbook biquads, as Suzune uses
    a, w = 10 ** (db / 40), 2 * math.pi * fc / fs
    c, al = math.cos(w), math.sin(w) / (2 * q)
    if kind == "PK":
        b, d = (1 + al * a, -2 * c, 1 - al * a), (1 + al / a, -2 * c, 1 - al / a)
    else:
        s, k = (1 if kind == "LSC" else -1), 2 * math.sqrt(a) * al
        b = (a * (a + 1 - s * (a - 1) * c + k), s * 2 * a * (a - 1 - s * (a + 1) * c), a * (a + 1 - s * (a - 1) * c - k))
        d = (a + 1 + s * (a - 1) * c + k, -s * 2 * (a - 1 + s * (a + 1) * c), a + 1 + s * (a - 1) * c - k)
    z = cmath.exp(-2j * math.pi * f / fs)
    return 20 * math.log10(abs((b[0] + b[1] * z + b[2] * z * z) / (d[0] + d[1] * z + d[2] * z * z)))

bad, index, readme = [], [], (ROOT / "README.md").read_text()
files = sorted(ROOT.glob("*/*/*.txt"))
for path in files:
    lines = [l for l in path.read_text().splitlines() if l and not l.startswith("#")]
    pre = re.fullmatch(r"Preamp: (-?[\d.]+) dB", lines[0]) if lines else None
    filters = [FILTER.match(l) for l in lines[1:]]
    if not pre or not filters or None in filters:
        bad.append(f"{path.name}: not a preset")
        continue
    bands = [(m[1], float(m[2]), float(m[3]), float(m[4])) for m in filters]
    peak = max(float(pre[1]) + sum(gain(*b, 20 * 1000 ** (i / 300)) for b in bands) for i in range(301))
    if peak > 0.2:
        bad.append(f"{path.name}: {peak:.1f} dB over full scale, lower the preamp")
    row = next((l for l in readme.splitlines() if f"]({quote(str(path.parent.relative_to(ROOT)))})" in l), None)
    if not row:
        bad.append(f"{path.parent.name}: not in the README")
        continue
    codec = re.search(r"`(\w{4}:\w{4})`", row)
    index.append(f"- [{path.stem}](./{quote(str(path.relative_to(ROOT)))}) by {codec[1] if codec else path.parts[-3]}\n")
(ROOT / "INDEX.md").write_text("Written by check.py; Suzune searches this list.\n\n" + "".join(index))
print(*bad, f"{len(files)} presets, {len(bad)} problems", sep="\n")
sys.exit(bool(bad) or not files)
