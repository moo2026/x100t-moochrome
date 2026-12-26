# SPDX-License-Identifier: GPL-2.0-or-later
"""Build a standalone offline page with Python and Zig."""
import base64
import json
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
ZIG = os.environ.get("ZIG", "zig")
PROFILES = json.loads((SRC / "profiles.json").read_text(encoding="utf-8"))


def matrix(values, n):
    if len(values) != n * n or any(type(x) is not int or abs(x) > 256 for x in values):
        raise ValueError("Invalid profile matrix")
    return [x + 1024 * (i % (n + 1) == 0) for i, x in enumerate(values)]


def tone_curve(highlight, shadow):
    # v24/tele_tone.c: map the 28 adjustments to evenly spaced display luma
    # samples. The camera's underlying tone curve is not available here.
    low = [28,60,96,134,174,212,240,256,244,208,152,88,44,16]
    high = [24,68,120,172,216,246,256,248,220,176,122,68,24]
    knots = [round(16383 * i / 27) for i in range(28)]
    for i, weight in enumerate(low, 1):
        knots[i] -= shadow * weight * 160 >> 8
    for i, weight in enumerate(high, 14):
        knots[i] += highlight * weight * 160 >> 8
    table = []
    for y in range(256):
        i, f = divmod(27*y, 255)
        table.append(round((knots[i]*(255-f) + knots[min(27, i+1)]*f) / 16383))
    assert table[0] == 0 and table[-1] == 255 and table == sorted(table)
    return table


def header():
    if len(PROFILES) != 13 or [p["name"] for p in PROFILES[7:10]] != ["ETERNA", "BLEACH BYPASS", "ACROS"]:
        raise ValueError("Expected 13 profiles in recipe order")

    def row(values):
        return "    {" + ",".join(map(str, values)) + "}"

    rows = []
    for modern, profiles in [(False, PROFILES[:7]), (True, PROFILES)]:
        for p in profiles:
            m = matrix(p["matrix"], 3)
            if modern:
                # v24/films23.py normalizes RGB deltas before use.
                for i in range(3):
                    m[4*i] += 1024 - sum(m[3*i:3*i+3])
            rows.append(row(m + matrix(p["chroma"], 2)))
    curves = [row(tone_curve(h, s)) for h, s in [(-2, -2), (2, 3), (1, 2)]]
    return ("static const short xc_colors[20][13]={\n" + ",\n".join(rows) +
            "\n};\nstatic const Byte xc_tone[3][256]={\n" + ",\n".join(curves) + "\n};\n")


def build(tmp):
    env = dict(os.environ, TMPDIR=str(tmp), ZIG_GLOBAL_CACHE_DIR=str(tmp / "global"),
               ZIG_LOCAL_CACHE_DIR=str(tmp / "local"))
    (tmp / "color_table.h").write_text(header(), encoding="ascii")
    objects = []
    for unit in ("web", "bank", "custom", "photo"):
        obj = tmp / (unit + ".o")
        subprocess.run([ZIG, "cc", "-target", "wasm32-freestanding", "-O3", "-g0",
                        "-nostdlib", "-I", tmp, "-c", SRC / (unit + ".c"), "-o", obj],
                       check=True, env=env)
        objects.append(obj)
    out = tmp / "custom.wasm"
    names = ("xc_window xc_check xc_choose xc_reset xc_get xc_put photo_size "
             "develop recipe loaded banks __heap_base").split()
    subprocess.run([ZIG, "wasm-ld", "--no-entry", "--export-memory", "--strip-all",
                    *["--export=" + n for n in names], *objects, "-o", out], check=True, env=env)
    return base64.b64encode(out.read_bytes()).decode("ascii")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="film-lab-") as scratch:
        wasm = build(Path(scratch))
    template = (SRC / "workbench.html").read_text(encoding="utf-8")
    names = json.dumps([p["cn"] for p in PROFILES], ensure_ascii=False).replace("<", "\\u003c")
    html = template.replace("__WASM__", wasm).replace("__LOOKS__", names)
    (ROOT / "index.html").write_bytes(html.encode("utf-8"))
    print("Built index.html")
