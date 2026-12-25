# SPDX-FileCopyrightText: 2026 moo
# SPDX-License-Identifier: LicenseRef-MITNC-1.0
# See ../LICENSE-MITNC-1.0
"""Only synthetic JPEGs are used."""
from pathlib import Path
from subprocess import run
import sys
import tempfile

from PIL import Image

script = Path(__file__).resolve().parents[1] / "tools" / "count.py"
with tempfile.TemporaryDirectory() as temp:
    root = Path(temp)
    for i, comment in enumerate([b"FujiMod NEG Manual", b"private text", None]):
        exif = Image.Exif()
        exif[0x8769] = {0xA002: 12 if i == 1 else 24, 0xA003: 16}
        if comment:
            exif[0x8769][0x9286] = b"ASCII\0\0\0" + comment
        Image.new("RGB", (24, 16)).save(root / f"private-{i}.JPG", exif=exif)
    args = [sys.executable, "-B", str(script), temp]
    result = run(args, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr
    assert result.stdout == "width,height,jpegs,exif_size_matches,fujimod_markers\n24,16,3,2,1\n"
    assert not result.stderr
    (root / "private-broken.jpg").write_bytes(b"invalid")
    failed = run(args, text=True, capture_output=True)
    assert failed.returncode and failed.stdout == result.stdout
    assert failed.stderr.strip() == "Unreadable JPEG candidates excluded: 1"
print("PASS anonymized counts, mismatched dimensions and unreadable input")
