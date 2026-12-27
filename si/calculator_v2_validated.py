"""Revised teaching example. Report the selected structure, including charge and stereochemistry. No neutralization is performed."""
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors


def calculate_properties(smiles, strip_salts=False):
    """Return a property dictionary for one SMILES string.

    strip_salts=False reports the input as given, which is the safer
    default: silently discarding a counterion changes the molecular
    weight a user is comparing against a catalogue entry.
    """
    if not isinstance(smiles, str) or not smiles.strip():
        return {"SMILES": smiles, "error": "empty or non-string input"}

    params = Chem.SmilesParserParams()
    params.parseName = False
    mol = Chem.MolFromSmiles(smiles.strip(), params)
    if mol is None or mol.GetNumAtoms() == 0:
        return {"SMILES": smiles, "error": "SMILES could not be parsed"}

    fragments = Chem.GetMolFrags(mol, asMols=True)
    if strip_salts and len(fragments) > 1:
        mol = max(fragments, key=lambda m: m.GetNumHeavyAtoms())

    centres = Chem.FindMolChiralCenters(
        mol, includeUnassigned=True, useLegacyImplementation=False
    )

    return {
        "SMILES": smiles,
        "Canonical isomeric SMILES": Chem.MolToSmiles(mol, isomericSmiles=True),
        "Molecular Formula": rdMolDescriptors.CalcMolFormula(mol),
        "Molecular Weight": round(Descriptors.MolWt(mol), 2),
        "LogP": round(Crippen.MolLogP(mol), 2),
        "TPSA": round(rdMolDescriptors.CalcTPSA(mol), 2),
        "H-Bond Donors": rdMolDescriptors.CalcNumHBD(mol),
        "H-Bond Acceptors": rdMolDescriptors.CalcNumHBA(mol),
        "Formal Charge": Chem.GetFormalCharge(mol),
        "Fragments in input": len(fragments),
        "Salt policy": "largest fragment kept" if strip_salts and len(fragments)>1 else "input kept as given",
        "Stereocentres": ";".join(f"{i}{t}" for i, t in centres) if centres else "none",
        "error": None,
    }


if __name__ == "__main__":
    for smi in ["CCO", "C[C@@H](C(=O)O)N", "C[C@H](C(=O)O)N",
                "CC(=O)[O-].[Na+]", "C1CC"]:
        r = calculate_properties(smi)
        print(r["SMILES"], "->", r["error"] or
              f"{r['Molecular Formula']}  MW {r['Molecular Weight']}  "
              f"stereo {r['Stereocentres']}  frags {r['Fragments in input']}")
