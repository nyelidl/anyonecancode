"""Compute reference values for the SI validation dataset.

Each row is a deliberate test of one failure mode a beginner's
AI-generated property calculator is likely to get wrong.
"""
import csv
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors
from rdkit import RDLogger
RDLogger.DisableLog("rdApp.*")

CASES = [
    # name, SMILES, what this row tests
    ("Ethanol", "CCO", "baseline sanity check"),
    ("Caffeine", "Cn1cnc2c1c(=O)n(C)c(=O)n2C", "heteroatoms, HBA counting"),
    ("Acetic acid", "CC(=O)O", "neutral reference for the salt pair"),
    ("Sodium acetate", "CC(=O)[O-].[Na+]", "multi-component salt"),
    ("L-alanine", "C[C@@H](C(=O)O)N", "stereochemistry preserved"),
    ("D-alanine", "C[C@H](C(=O)O)N", "enantiomer: same MW, different CIP"),
    ("2-Pyridone", "O=c1cccc[nH]1", "tautomer A"),
    ("2-Hydroxypyridine", "Oc1ccccn1", "tautomer B: same formula, different HBA"),
    ("Invalid SMILES", "C1CC", "must fail gracefully, not crash"),
]

rows = []
for name, smi, tests in CASES:
    mol = Chem.MolFromSmiles(smi)
    if mol is None:
        rows.append({
            "name": name, "smiles": smi, "tests": tests,
            "parsed": "FAIL (expected)", "formula": "-", "mw": "-",
            "heavy_atoms": "-", "logp": "-", "hbd": "-", "hba": "-",
            "tpsa": "-", "formal_charge": "-", "n_fragments": "-", "cip": "-",
        })
        continue

    frags = Chem.GetMolFrags(mol, asMols=True)
    centers = Chem.FindMolChiralCenters(mol, includeUnassigned=True, useLegacyImplementation=False)
    cip = ";".join(f"{i}{t}" for i, t in centers) if centers else "none"

    rows.append({
        "name": name,
        "smiles": smi,
        "tests": tests,
        "parsed": "OK",
        "formula": rdMolDescriptors.CalcMolFormula(mol),
        "mw": f"{Descriptors.MolWt(mol):.2f}",
        "heavy_atoms": mol.GetNumHeavyAtoms(),
        "logp": f"{Crippen.MolLogP(mol):.2f}",
        "hbd": rdMolDescriptors.CalcNumHBD(mol),
        "hba": rdMolDescriptors.CalcNumHBA(mol),
        "tpsa": f"{rdMolDescriptors.CalcTPSA(mol):.2f}",
        "formal_charge": Chem.GetFormalCharge(mol),
        "n_fragments": len(frags),
        "cip": cip,
    })

fields = ["name", "smiles", "tests", "parsed", "formula", "mw", "heavy_atoms",
          "logp", "hbd", "hba", "tpsa", "formal_charge", "n_fragments", "cip"]

from pathlib import Path
target = Path(__file__).resolve().parents[1] / "data" / "regenerated.csv"
with target.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)

hdr = ["name", "formula", "mw", "logp", "hbd", "hba", "tpsa", "formal_charge", "n_fragments", "cip"]
print(" | ".join(hdr))
for r in rows:
    print(" | ".join(str(r[k]) for k in hdr))

from rdkit import rdBase
print("\nRDKit version:", rdBase.rdkitVersion)
