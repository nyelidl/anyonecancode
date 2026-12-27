# S6. Reproducibility and further development

## Reproduce the supplied results

The local checks used Python 3.12.16, RDKit 2026.09.3, pandas 3.0.5 and Streamlit 1.69.0. The labels “initial” and “revised” refer to the two teaching scripts. They do not identify independent AI generations.

To inspect the source of the numerical values, run the command below. Compare data/regenerated.csv with data/validation_set.csv by field. The original reference table remains unchanged.

```
python scripts/build_validation_set.py
```

Repeating a function three times in one process checks short-term repeatability. To test portability, repeat S3–S5 in a clean installation and record any differences.

## Record your own development process

Keep the prompts, original code, software versions and validation results for each run. Document any errors and subsequent corrections.

On 27 December 2026, we supplied the same English specification (P3) and coding prompt (P4) to three OpenAI Codex agents in separate contexts. Each first script was tested without modification using Python 3.12.16 and RDKit 2026.09.3. The exact model snapshot and sampling settings were unavailable.

### Table S3. Validation results for three separately generated scripts

| Validation | Run 1 | Run 2 | Run 3 |
|---|---:|---:|---:|
| L1 Execution | 8/8 | 8/8 | 8/8 |
| L2 Invalid input | 4/4 | 4/4 | 4/4 |
| L3 Numerical agreement | 24/24 | 24/24 | 24/24 |
| L4 Chemical checks | 13/13 | 13/13 | 13/13 |
| L5 Repeatability | 8/8 | 8/8 | 8/8 |
| **Total** | **57/57** | **57/57** | **57/57** |
| First failure | None | None | None |
| Repair | None | None | None |

All three implementations differed and passed all checks in Table S1. These results apply only to the examples tested. Figure 1c compares two teaching scripts in a separate exercise.

The file Table_S3_Three_Runs.zip in the repository root contains the prompt, original responses, scripts, validation logs and results. Extract it into a separate folder and follow its README.md.

## Share only what you can release

Keep passwords, unpublished structures and confidential data out of public prompts and repositories. Check permissions for any plugins. Archive the reviewed code, input data, dependency versions and test logs with a release identifier. A hosted app may change.

## A question for the next project

If several agents divide a larger task, such as dynamic docking with DFDD (Letter, reference 7), which decisions require a chemist’s review? Choose one decision and write down the evidence you would request before accepting it.
