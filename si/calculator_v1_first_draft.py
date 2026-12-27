"""Minimal teaching example. It assumes a valid SMILES string and reports five descriptors. Use v2 for the rest of the tutorial."""
from rdkit import Chem
from rdkit.Chem import Descriptors, Crippen, rdMolDescriptors


def calculate_properties(smiles):
    mol = Chem.MolFromSmiles(smiles)
    return {
        "SMILES": smiles,
        "Molecular Weight": round(Descriptors.MolWt(mol), 2),
        "LogP": round(Crippen.MolLogP(mol), 2),
        "TPSA": round(rdMolDescriptors.CalcTPSA(mol), 2),
        "H-Bond Donors": rdMolDescriptors.CalcNumHBD(mol),
        "H-Bond Acceptors": rdMolDescriptors.CalcNumHBA(mol),
    }


if __name__ == "__main__":
    for smi in ["CCO", "Cn1cnc2c1c(=O)n(C)c(=O)n2C"]:
        print(calculate_properties(smi))
