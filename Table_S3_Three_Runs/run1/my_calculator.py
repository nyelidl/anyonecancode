from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, rdMolDescriptors


def calculate_properties(smiles, strip_salts=False):
    """Return molecular properties for a SMILES string."""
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
    salt_policy = "input kept as given"
    if strip_salts and fragment_count > 1:
        # max returns the first fragment in the event of a tie.
        mol = max(fragments, key=lambda fragment: fragment.GetNumHeavyAtoms())
        salt_policy = "largest fragment kept"

    centres = Chem.FindMolChiralCenters(
        mol, force=True, includeUnassigned=True, includeCIP=True,
        useLegacyImplementation=False,
    )
    stereocentres = ";".join(
        f"{index}{label.upper()}" for index, label in sorted(centres)
    )

    return {
        "SMILES": smiles,
        "Canonical isomeric SMILES": Chem.MolToSmiles(
            mol, canonical=True, isomericSmiles=True
        ),
        "Molecular Formula": rdMolDescriptors.CalcMolFormula(mol),
        "Formal Charge": Chem.GetFormalCharge(mol),
        "Fragments in input": fragment_count,
        "Salt policy": salt_policy,
        "Stereocentres": stereocentres or "none",
        "Molecular Weight": round(Descriptors.MolWt(mol), 2),  # g/mol
        "LogP": round(Crippen.MolLogP(mol), 2),
        "TPSA": round(rdMolDescriptors.CalcTPSA(mol), 2),  # Å²
        "H-Bond Donors": rdMolDescriptors.CalcNumHBD(mol),
        "H-Bond Acceptors": rdMolDescriptors.CalcNumHBA(mol),
        "error": None,
    }


if __name__ == "__main__":
    ethanol = calculate_properties("CCO")
    assert ethanol["error"] is None
    assert ethanol["Molecular Formula"] == "C2H6O"
    assert ethanol["Molecular Weight"] == 46.07
    assert ethanol["H-Bond Donors"] == ethanol["H-Bond Acceptors"] == 1
    assert ethanol["Stereocentres"] == "none"
    print(ethanol)
