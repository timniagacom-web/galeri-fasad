#!/usr/bin/env python3
"""Tulis .build/internal/prompt.json (GF-ID -> prompt sumber) dari arsip prompt CSV.

HANYA untuk build internal/SaaS. Build publik tidak membaca file ini
(virtual:prompt-sumber kosong di mode publik), dan rakit-deploy.mjs
memeriksa teks prompt tidak bocor ke deploy-out.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT.parent.parent / "arsip-prompt" / "gambar" / "arsip-prompt" / "arsip-prompt-galeri-fasad.csv"
OUT = ROOT / ".build" / "internal" / "prompt.json"
DIKECUALIKAN = ROOT / "src" / "data" / "dikecualikan.json"


def main() -> int:
    if not CSV.exists():
        print(f"arsip prompt tidak ada: {CSV}", file=sys.stderr)
        return 1
    dk = json.loads(DIKECUALIKAN.read_text(encoding="utf-8"))
    kecuali = set(dk.get("id") or [])
    prompt = {}
    with CSV.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            gid = (row.get("id") or "").strip()
            teks = (row.get("prompt") or "").strip()
            if gid and teks and gid not in kecuali and row.get("status") == "dipakai":
                prompt[gid] = teks
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(prompt, ensure_ascii=False), encoding="utf-8")
    print(f"prompt internal: {len(prompt)} desain -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
