#!/usr/bin/env python3
"""
Ubah semua ukuran px di file CSS jadi rem, supaya seluruh tampilan website
ikut membesar/mengecil secara proporsional mengikuti lebar layar.

Pemakaian (di Terminal, di folder yang sama dengan file CSS-mu):
    python3 px-to-rem.py "Style Portfolio.css"

Hasilnya file baru "Style Portfolio-rem.css". File aslimu tidak diubah.
"""
import re
import sys
from pathlib import Path

BASE = 16           # 1rem = 16px pada lebar desain 1440px
KEEP_PX_UP_TO = 2   # garis tipis (border/outline <= 2px) tetap px supaya tidak buram

ROOT_RULE = (
    "/* Skala otomatis: 1rem = 16px pada layar 1440px,\n"
    "   lalu ikut membesar/mengecil mengikuti lebar layar (12px - 24px) */\n"
    "html {\n"
    "    font-size: clamp(12px, 1.1111vw, 24px);\n"
    "}\n\n"
)

# angka + px, tapi bukan bagian dari kata/angka lain.
# Isi url(...) dilewati supaya nama file seperti "foto-100px.png" tidak rusak.
PX = re.compile(r'url\([^)]*\)|(?<![\w.])(-?(?:\d+\.?\d*|\.\d+))px\b')


def main():
    if len(sys.argv) != 2:
        print('Pemakaian: python3 px-to-rem.py "Style Portfolio.css"')
        sys.exit(1)

    src = Path(sys.argv[1])
    if not src.is_file():
        print(f"File tidak ditemukan: {src}")
        sys.exit(1)

    out = src.with_name(f"{src.stem}-rem{src.suffix}")
    changed = 0

    def to_rem(m):
        nonlocal changed
        if m.group(1) is None:             # isi url(...), biarkan
            return m.group(0)
        n = float(m.group(1))
        if abs(n) <= KEEP_PX_UP_TO:
            return m.group(0)
        changed += 1
        rem = f"{n / BASE:.5f}".rstrip("0").rstrip(".")
        return f"{rem}rem"

    result = []
    for line in src.read_text(encoding="utf-8").splitlines(keepends=True):
        if line.lstrip().startswith("@media"):
            result.append(line)            # breakpoint @media tetap px
        else:
            result.append(PX.sub(to_rem, line))

    out.write_text(ROOT_RULE + "".join(result), encoding="utf-8")
    print(f"Selesai: {changed} ukuran diubah ke rem.")
    print(f"Hasil: {out}")


if __name__ == "__main__":
    main()