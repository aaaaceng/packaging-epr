#!/usr/bin/env python3
"""Aggregate packaging BOM weight by state x material. No dependencies.

Input CSV columns: sku,component,material,state,weight_per_unit,weight_unit,units_sold
Optional columns are ignored. Units: g, kg, oz, lb.
Output: CSV and/or Markdown totals in kg and lb. Row errors go to stderr with line
numbers; exit code 2 if any row failed, so a report is never built on silent drops.
"""
import argparse, csv, sys
from collections import defaultdict

TO_KG = {"g": 0.001, "kg": 1.0, "oz": 0.028349523125, "lb": 0.45359237}
KG_TO_LB = 2.2046226218
REQUIRED = ["sku", "component", "material", "state", "weight_per_unit", "weight_unit", "units_sold"]

def aggregate(rows):
    totals = defaultdict(float)
    errors = []
    for lineno, row in rows:
        try:
            material = (row.get("material") or "").strip()
            state = (row.get("state") or "").strip().upper()
            unit = (row.get("weight_unit") or "").strip().lower()
            if not material or not state:
                raise ValueError("material and state are required")
            if unit not in TO_KG:
                raise ValueError(f"unknown weight_unit {unit!r} (use g/kg/oz/lb)")
            weight = float(row["weight_per_unit"])
            units = float(row["units_sold"])
            if weight < 0 or units < 0:
                raise ValueError("weight_per_unit and units_sold must be >= 0")
            totals[(state, material)] += weight * TO_KG[unit] * units
        except (TypeError, ValueError) as exc:
            errors.append(f"line {lineno}: {exc}")
    return totals, errors

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("bom", help="packaging BOM CSV")
    ap.add_argument("--csv", help="write totals CSV here")
    ap.add_argument("--md", help="write totals Markdown here")
    args = ap.parse_args(argv)
    with open(args.bom, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            print(f"missing columns: {', '.join(missing)}", file=sys.stderr)
            return 2
        rows = [(reader.line_num, row) for row in reader]
    totals, errors = aggregate(rows)
    for e in errors:
        print(e, file=sys.stderr)
    items = sorted(totals.items())
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            out = csv.writer(fh)
            out.writerow(["state", "material", "total_kg", "total_lb"])
            for (state, material), kg in items:
                out.writerow([state, material, f"{kg:.3f}", f"{kg*KG_TO_LB:.3f}"])
    lines = ["| State | Material | Total kg | Total lb |", "|---|---|---:|---:|"]
    lines += [f"| {s} | {m} | {kg:.3f} | {kg*KG_TO_LB:.3f} |" for (s, m), kg in items]
    md = "\n".join(lines) + "\n"
    if args.md:
        open(args.md, "w", encoding="utf-8").write(md)
    else:
        print(md, end="")
    return 2 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
