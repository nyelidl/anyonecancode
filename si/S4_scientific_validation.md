# S4. Checking the chemistry

## Reproduce Figure 1c

Run notebook step 4 or the two commands below separately. The initial script deliberately fails some checks and the checker returns exit code 1. The revised example should return 0.

```
python scripts/validate_calculator.py si/calculator_v1_first_draft.py
python scripts/validate_calculator.py si/calculator_v2_validated.py
```

### Table S1. Checks passed by the two teaching scripts

| Check | Initial | Revised | What is counted |
|---|---|---|---|
| L1 Execution | 8/8 | 8/8 | Each valid input returns three descriptor fields. |
| L2 Invalid input | 0/4 | 4/4 | C1CC, empty text, spaces and None give an error without scores. |
| L3 Numerical agreement | 24/24 | 24/24 | Three values for each of eight valid molecules. |
| L4 Chemical checks | 0/13 | 13/13 | Eight property groups, three stereo checks and two salt checks. |
| L5 Repeatability | 8/8 | 8/8 | Three identical results per input within one process. |

The logs in checks/ record each test. A missing field counts as a failed check. The initial script retains the original SMILES but omits the explicit configuration. Its L4 count does not mean that it generated 13 incorrect structures.

### Why do both scripts pass all 24 numerical checks?

The test compares Molecular Weight, LogP and TPSA with data/validation_set.csv. Each rounded value has an absolute tolerance of 0.01. The same RDKit release produced the stored table. Agreement shows consistency with this implementation. It cannot establish experimental accuracy.

The reference table has eight valid structures and one invalid entry. It differs from the eight-row batch example in S3. L2 uses four separate invalid inputs. L4 checks the formula, formal charge, fragment count and both hydrogen-bond counts together for each valid molecule.

## Test your own script

Review my_calculator.py first. The checker imports and executes it. Compare the field names with P3 before interpreting any failure.

```
python scripts/validate_calculator.py my_calculator.py
```

A missing key can indicate a naming mismatch. Check the returned dictionary, then decide whether the chemical rule or the implementation needs revision.

## S4. Worked examples

### Alanine and stereochemistry (Figure 1b)

Both alanine enantiomers give 89.09 g/mol, calculated logP −0.58 and TPSA 63.32 Å². Which output tells them apart? Compare the stereocentre labels for the specific strings below.

| Input | SMILES | Stereocentres |
|---|---|---|
| L-alanine | C[C@@H](C(=O)O)N | 1S |
| D-alanine | C[C@H](C(=O)O)N | 1R |
| Unspecified | CC(N)C(=O)O | 1? |

The 1 denotes the zero-based atom index for these inputs. The meaning of @ and @@ depends on the order of neighbouring atoms. Compare the assigned configurations when the input order changes.

### Selecting acetate and adding a proton

Run notebook step 5 or follow S5. Keep both ions first. Then select the largest fragment and compare it with acetic acid entered separately.

| Species | Formula | Molar mass (g/mol) | Net charge |
|---|---|---|---|
| Sodium acetate | C₂H₃NaO₂ | 82.03 | 0 |
| Acetate | C₂H₃O₂⁻ | 59.04 | −1 |
| Acetic acid | C₂H₄O₂ | 60.05 | 0 |

The default input CC(=O)[O-].[Na+] contains two fragments. Selecting acetate retains its negative charge. To obtain acetic acid, enter CC(=O)O. The selection step adds no proton. The program counts the fragments in the original input even after selection.

### Same formula, different bonding

Both 2-pyridone and 2-hydroxypyridine have formula C₅H₅NO. For the structures in the reference table, RDKit counts one and two hydrogen-bond acceptors, respectively. Each has one donor. Inspect the input structures before explaining the difference.

### From a docking question to a function (Figure 2)

Ask, “How can I automate docking for a set of ligands? Before writing code, list the tasks and a test for each.” Compare the reply with Figure 2b. Pick one task, such as measuring a distance.

Give the agent data/4m2u_sites.pdb and ask, “Write a Python function that reports the closest ligand nitrogen to zinc in 4M2U and gives both Zn–N distances in Å.”

Run notebook step 6 or python scripts/check_4m2u.py. In chain A, the distances from Zn301 to dorzolamide (ETS 302) are 2.04 Å for N13 (sulfonamide) and 6.79 Å for N14 (ethylamino). The published docking analysis reported a contact with N14 [5].

The revised pKaNET Cloud+ rule changed the predicted net charge at pH 7.4 from +1 to 0 [5]. Crystal distances cannot establish proton positions. Figure 2c includes His94, His96 and His119 (PyMOL). The file contains only zinc and the ligand. Source: doi.org/10.2210/pdb4M2U/pdb.
