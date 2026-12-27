# Table S3 | Three separate code generations

## Generate the scripts

1. Use the same model, tool and settings for all three runs. Start a fresh conversation for each run. Disable access to earlier conversations, local files and tools. Record the date, model label and any settings visible to you. Mark unavailable settings as unknown.
2. Paste prompt.txt unchanged. It combines the English requirements accompanying P3 with P4 and a fixed response format. The separate prompt-writing step in P3 is omitted to keep the specification constant. Do not provide the validation table, checker, teaching scripts or results of earlier runs.
3. Save the first answer as response.md in run1, run2 or run3. Copy only the contents of the Python code block to my_calculator.py in the same folder. Preserve the code exactly. Record incomplete or missing output and do not request a replacement. Review generated code for safety before execution.
4. In a Python 3.12 environment, install the dependencies with python -m pip install -r requirements.txt and run python evaluate.py. Use a separate environment with no secrets. The command executes the generated code and writes Table_S3.csv and per-run logs. Archive any previous logs before repeating. Missing scripts are skipped by the evaluator and must be recorded as missing, never as passes.
5. Report first attempts without repairs. If no check failed, write “None” and “No repair attempted”. Record any later repairs separately.

## Interpretation

Use Table S1 for definitions. L1 has 8 checks, L2 has 4, L3 has 24, L4 has 13, and L5 has 8. An import failure is a failed run with unavailable counts. L5 measures repeatability within a process. The three generations address variation across generated scripts. A passing script can still contain errors outside the test set. The checks use RDKit reference values. Three generations do not establish a model-wide success rate.
