"""Batch wrapper around the validated calculator (P5 in the prompt library).

Usage:
    python si/batch_calculator.py input.csv output.csv

The input CSV needs a `smiles` column; a `name` column is used if present.
One malformed row does not stop the run: the failure is recorded in the
`error` column and processing continues.

This file deliberately imports the calculation function rather than holding
its own copy, so that the version run in batch is the version that passed
validation.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from calculator_v2_validated import calculate_properties  # noqa: E402

FIELDS = [
    "name", "SMILES", "Canonical isomeric SMILES", "Molecular Formula",
    "Molecular Weight", "LogP", "TPSA", "H-Bond Donors", "H-Bond Acceptors",
    "Formal Charge", "Fragments in input", "Salt policy", "Stereocentres",
    "error",
]


def run_batch(in_path, out_path, strip_salts=False):
    ok = failed = 0
    with open(in_path, newline="") as fh:
        rows = list(csv.DictReader(fh))

    if not rows or "smiles" not in {k.lower() for k in rows[0]}:
        raise SystemExit(f"{in_path}: no 'smiles' column found")

    key = next(k for k in rows[0] if k.lower() == "smiles")
    name_key = next((k for k in rows[0] if k.lower() == "name"), None)

    out_rows = []
    for row in rows:
        result = calculate_properties(row[key], strip_salts=strip_salts)
        result["name"] = row.get(name_key, "") if name_key else ""
        out_rows.append({f: result.get(f, "") for f in FIELDS})
        if result.get("error"):
            failed += 1
        else:
            ok += 1

    with open(out_path, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(out_rows)

    return ok, failed


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: python si/batch_calculator.py <input.csv> <output.csv>")
    n_ok, n_bad = run_batch(sys.argv[1], sys.argv[2])
    print(f"{n_ok} molecules processed, {n_bad} failed, written to {sys.argv[2]}")
