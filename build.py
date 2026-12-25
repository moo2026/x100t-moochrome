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


def header():
    if len(PROFILES) != 7:
        raise ValueError("Expected seven profiles in display order")
    rows = []
    for p in PROFILES:
        values = matrix(p["matrix"], 3) + matrix(p["chroma"], 2)
        rows.append("    {" + ",".join(map(str, values)) + "}")
    return "static const short xc_colors[7][13]={\n" + ",\n".join(rows) + "\n};\n"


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
