# SPDX-FileCopyrightText: 2026 moo
# SPDX-License-Identifier: LicenseRef-MITNC-1.0
# See ../LICENSE-MITNC-1.0
"""Summarize a single directory of JPEGs without printing free-form metadata."""
from collections import Counter
import csv
from pathlib import Path
import sys
import warnings

from PIL import Image


def has_marker(raw):
    if isinstance(raw, bytes):
        # Accept the conventional ASCII header, or an unprefixed plain comment.
        if raw.startswith(b'ASCII\0\0\0'):
            raw = raw[8:]
        raw = raw.decode("ascii", errors="replace")
    return isinstance(raw, str) and raw.lstrip().startswith("FujiMod ")


def summarize(folder):
    counts = Counter()
    errors = 0
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for path in folder.iterdir():
            if path.name.startswith(".") or path.is_symlink() or path.suffix.lower() not in {".jpg", ".jpeg"}:
                continue
            try:
                with Image.open(path, formats=["JPEG"]) as image:
                    exif = image.getexif().get_ifd(0x8769)
                    expected = (exif.get(0xA002), exif.get(0xA003))
                    size = image.size
                    marker = has_marker(exif.get(0x9286))
                    image.load()
                    counts[size, expected == size, marker] += 1
            except Exception:
                # Keep paths and arbitrary metadata out of shared output.
                errors += 1
    return counts, errors


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 tools/count.py DIRECTORY")
    try:
        counts, errors = summarize(Path(sys.argv[1]))
    except (OSError, ValueError):
        sys.exit("Cannot read directory")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["width", "height", "jpegs", "exif_size_matches", "fujimod_markers"])
    for size in sorted({key[0] for key in counts}):
        rows = [(ok, tag, n) for (s, ok, tag), n in counts.items() if s == size]
        writer.writerow([*size, sum(n for _, _, n in rows),
                         sum(n for ok, _, n in rows if ok), sum(n for _, tag, n in rows if tag)])
    if errors:
        sys.exit(f"Unreadable JPEG candidates excluded: {errors}")
    if not counts:
        sys.exit("No matching JPEG files")


if __name__ == "__main__":
    main()
