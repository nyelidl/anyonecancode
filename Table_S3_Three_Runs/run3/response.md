Save this as `my_calculator.py`.

1. Validate the input and parse the SMILES while preserving the original value for the result.
2. Count all fragments. If salt stripping applies, select the first fragment with the most heavy atoms and retain its charge.
3. Identify stereocentres using the selected molecule’s zero-based atom indices. A question mark indicates unassigned stereochemistry.
4. Calculate the descriptors and round molecular weight (g/mol), estimated LogP and TPSA (Å²) to two decimal places.
5. Run the file directly to check ethanol and print its result. Importing the module skips the test.

```python
from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, rdMolDescriptors


def calculate_properties(smiles, strip_salts=False):
    """Calculate properties for the full input or its largest fragment."""
    if not isinstance(smiles, str) or not smiles.strip():
        return {"SMILES": smiles, "error": "Expected a non-empty SMILES string."}

    params = Chem.SmilesParserParams()
    params.parseName = False
    try:
        mol = Chem.MolFromSmiles(smiles.strip(), params)
    except (ValueError, RuntimeError, OverflowError):
        mol = None

    if mol is None or mol.GetNumAtoms() == 0:
        return {"SMILES": smiles, "error": "Invalid SMILES."}

    fragments = Chem.GetMolFrags(mol, asMols=True)
    fragment_count = len(fragments)
    policy = "input kept as given"

    if strip_salts and fragment_count > 1:
        # max returns the first fragment in case of a tie.
        mol = max(fragments, key=lambda fragment: fragment.GetNumHeavyAtoms())
        policy = "largest fragment kept"

    centres = Chem.FindMolChiralCenters(
        mol, includeUnassigned=True, includeCIP=True, useLegacyImplementation=False
    )
    stereo = ";".join(f"{index}{label}" for index, label in sorted(centres))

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
        "Molecular Weight": round(Descriptors.MolWt(mol), 2),
        "LogP": round(Crippen.MolLogP(mol), 2),
        "TPSA": round(rdMolDescriptors.CalcTPSA(mol), 2),
        "H-Bond Donors": rdMolDescriptors.CalcNumHBD(mol),
        "H-Bond Acceptors": rdMolDescriptors.CalcNumHBA(mol),
        "error": None,
    }


if __name__ == "__main__":
    ethanol = calculate_properties("CCO")
    assert ethanol["error"] is None
    assert ethanol["Molecular Formula"] == "C2H6O"
    assert ethanol["H-Bond Donors"] == ethanol["H-Bond Acceptors"] == 1
    assert ethanol["Stereocentres"] == "none"
    print(ethanol)
```

I haven’t run the ethanol test.
