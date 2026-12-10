#!/usr/bin/env python3
"""Tulis satu baris entry ke berkas keluaran.

Barisnya dirakit dari potongan-potongan kecil di bawah, dicek
terhadap aturan gate, lalu ditulis sebagai byte UTF-8 yang sama
di setiap jalan.
"""

import os
import sys
import unicodedata
from pathlib import Path

# Potongan kalimat, urut seperti diucapkan tiap malam di wastafel.
POTONGAN = (
    "Kotak bekalnya mana?",
    "Tutup birunya mana?",
    "Sendoknya mana?",
    "Ibu hitung tiap malam ya,",
    "Tupperware Ibu kurang satu saja,",
    "besok bekalmu Ibu bungkus daun pisang!",
)

BATAS_MAKS = 200


def rakit():
    return " ".join(POTONGAN)


def cek(baris):
    """Tolak baris yang melanggar gate. Diam kalau lolos."""
    if not baris:
        raise ValueError("baris kosong")
    if len(baris) > BATAS_MAKS:
        raise ValueError(f"baris {len(baris)} karakter, batas {BATAS_MAKS}")
    if "\n" in baris or "\r" in baris:
        raise ValueError("baris harus satu baris saja")
    for huruf in baris:
        if unicodedata.category(huruf) == "Cc":
            raise ValueError(f"karakter kontrol terlarang: U+{ord(huruf):04X}")
    # Pastikan bisa di-encode UTF-8 tanpa error.
    baris.encode("utf-8")


def tujuan():
    """Pilih berkas tujuan: /output/entry.txt, cadangannya ./entry.txt."""
    folder_env = os.environ.get("OUTPUT_DIR")
    if folder_env:
        return Path(folder_env) / "entry.txt"
    folder_utama = Path("/output")
    if folder_utama.is_dir() and os.access(folder_utama, os.W_OK):
        return folder_utama / "entry.txt"
    return Path.cwd() / "entry.txt"


def main():
    baris = rakit()
    try:
        cek(baris)
    except ValueError as galat:
        print(f"gate gagal: {galat}", file=sys.stderr)
        return 1

    berkas = tujuan()
    # Tanpa newline di ekor: byte berkas persis sama dengan teks entry.
    data = baris.encode("utf-8")
    try:
        berkas.write_bytes(data)
    except OSError:
        # /output bisa saja ada tapi menolak ditulis di tengah jalan.
        berkas = Path.cwd() / "entry.txt"
        berkas.write_bytes(data)

    print(f"tertulis: {berkas} ({len(baris)} karakter)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
