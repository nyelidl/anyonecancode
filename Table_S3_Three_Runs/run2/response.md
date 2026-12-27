Save the following as `my_calculator.py`. The function validates the input, counts disconnected fragments, and optionally selects the largest by heavy-atom count. Python’s `max` keeps the first fragment in a tie. The function then identifies stereocentres and calculates the properties on the selected molecule, preserving its charge. Running the file directly prints the ethanol result. I haven’t executed the code.

```python
from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, rdMolDescriptors


def calculate_properties(smiles, strip_salts=False):
    """Calculate molecular properties for a SMILES string."""
    if not isinstance(smiles, str) or not smiles.strip():
        return {"SMILES": smiles, "error": "Expected a non-empty SMILES string."}

    params = Chem.SmilesParserParams()
    params.parseName = False
    mol = Chem.MolFromSmiles(smiles.strip(), params)
    if mol is None or mol.GetNumAtoms() == 0:
        return {"SMILES": smiles, "error": "Invalid or empty SMILES."}

    fragments = Chem.GetMolFrags(mol, asMols=True)
    fragment_count = len(fragments)
    policy = "input kept as given"
    if strip_salts and fragment_count > 1:
        mol = max(fragments, key=lambda fragment: fragment.GetNumHeavyAtoms())
        policy = "largest fragment kept"

    centres = Chem.FindMolChiralCenters(
        mol, force=True, includeUnassigned=True, useLegacyImplementation=False
    )
    stereo = ";".join(f"{index}{label.upper()}" for index, label in centres)

    return {
        "SMILES": smiles,
        "Canonical isomeric SMILES": Chem.MolToSmiles(
            mol, canonical=True, isomericSmiles=True
        ),
        "Molecular Formula": rdMolDescriptors.CalcMolFormula(mol),
        "Formal Charge": Chem.GetFormalCharge(mol),
        "Fragments in input": fragment_count,
        "Salt policy": policy,
        "Stereocentres": stereo or "none",
        "Molecular Weight": round(Descriptors.MolWt(mol), 2),  # g/mol
        "LogP": round(Crippen.MolLogP(mol), 2),  # Calculated estimate
        "TPSA": round(rdMolDescriptors.CalcTPSA(mol), 2),  # Å²
        "H-Bond Donors": rdMolDescriptors.CalcNumHBD(mol),
        "H-Bond Acceptors": rdMolDescriptors.CalcNumHBA(mol),
        "error": None,
    }


if __name__ == "__main__":
    ethanol = calculate_properties("CCO")
    assert ethanol["error"] is None
    assert ethanol["Molecular Formula"] == "C2H6O"
    assert ethanol["H-Bond Donors"] == ethanol["H-Bond Acceptors"] == 1
    print(ethanol)
```
