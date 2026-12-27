# S3. From one molecule to a CSV file

## Check the calculation before you run it

Read the function or ask the agent to explain it line by line. Which structure reaches RDKit? Does the code silently remove a counterion? Confirm that the function returns a result for one input before adding a loop. Run only code you have reviewed.

In the notebook, use steps 2 and 3. For local Python, run the following commands separately.

```
python si/calculator_v1_first_draft.py
python si/calculator_v2_validated.py
```

The initial script prints ethanol and caffeine. The revised script also demonstrates how to report chemical identity and handle an invalid input. A warning about C1CC is expected. The first script assumes valid input and is intentionally incomplete.

### What does the output mean?

The field Molecular Weight contains the RDKit MolWt value. For ethanol (CCO), the corresponding molar mass is 46.07 g/mol. The LogP field gives a calculated estimate. TPSA is the topological polar surface area in Å².

## Read the file in order

```
python si/batch_calculator.py data/example_input.csv my_output.csv
```

Open my_output.csv alongside data/example_output.csv. Count the data rows without the header. Keep the failed row so that names and results stay aligned.

| Row | Input | Expected result |
|---|---|---|
| 1 | Ethanol | 46.07 g/mol |
| 2–3 | Caffeine and aspirin | 194.19 and 180.16 g/mol |
| 4–5 | L-alanine and D-alanine | 1S and 1R for this input order |
| 6 | Sodium acetate | Two fragments, net charge 0 |
| 7 | C1CC | Incomplete ring. Record an error. |
| 8 | Ibuprofen | 206.28 g/mol. Processing continues. |

The label 10? indicates that the configuration at atom index 10 is unspecified. It does not identify a racemic sample. Atom indices depend on the order of the input.

## If the output differs

Give the assistant the input, expected value, observed value and source of your expectation. Include a short error message if available. Review the proposed change, then repeat the original test. Keep the expected values fixed.
