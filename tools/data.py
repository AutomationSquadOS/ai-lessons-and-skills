#!/usr/bin/env python3
"""Check the hand-kept comparison tables in data/. Exits 1 on any fault.

Each row is one number read on the maker's own page; as_of is the day that page was read.
Edit the CSV, then run: python3 tools/data.py
"""
import csv, datetime, pathlib, sys

COLS = ["item", "measure", "value", "unit", "as_of", "source_url"]
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
readme = (DATA / "README.md").read_text(encoding="utf-8")
faults, total = [], 0
files = sorted(DATA.glob("*.csv"))
for f in files:
    raw = f.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        faults.append(f"{f.name}: has a byte order mark")
    with f.open(encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        rows = list(rd)
    if rd.fieldnames != COLS:
        faults.append(f"{f.name}: headers are {rd.fieldnames}")
        continue
    if f"({f.name})" not in readme:
        faults.append(f"{f.name}: not listed in data/README.md")
    seen = set()
    for n, r in enumerate(rows, 2):
        try:
            float(r["value"])
            if datetime.date.fromisoformat(r["as_of"]) > datetime.date.today():
                raise ValueError("as_of is in the future")
            if not r["source_url"].startswith("https://") or not all(r[c] and r[c] == r[c].strip() for c in COLS):
                raise ValueError("empty cell or bad link")
        except (ValueError, TypeError) as e:
            faults.append(f"{f.name}:{n}: {e}")
        if (r["item"], r["measure"]) in seen:
            faults.append(f"{f.name}:{n}: repeated row")
        seen.add((r["item"], r["measure"]))
    total += len(rows)
if not files:
    faults.append("no csv files")
print("\n".join(faults) or f"ok: {len(files)} tables, {total} numbers")
sys.exit(bool(faults))
