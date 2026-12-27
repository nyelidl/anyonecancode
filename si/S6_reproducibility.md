# S6. Reproducibility and further development

## Reproduce the supplied results

The local checks used Python 3.12.16, RDKit 2026.09.3, pandas 3.0.5 and Streamlit 1.69.0. The labels “initial” and “revised” refer to the two teaching scripts. They do not identify independent AI generations.

To inspect the source of the numerical values, run the command below. Compare data/regenerated.csv with data/validation_set.csv by field. The original reference table remains unchanged.

```
python scripts/build_validation_set.py
```

Repeating a function three times in one process checks short-term repeatability. To test portability, repeat S3–S5 in a clean installation and record any differences.

## Record your own development process

Keep the approved P3 specification, the P4 request and the first script before editing. Save each revision with a brief explanation. Record who checked the scientific assumptions and what the assistant contributed.

### Table S3. Optional worksheet for three separate code generations

| Record | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Model, tool and date | | | |
| Prompt and file versions | | | |
| Python and RDKit versions | | | |
| L1–L5 counts | | | |
| First failure and repair | | | |

Use a fresh conversation for each run and keep the prompt, settings and supplied files fixed. Record an import failure as a failure. Test repairs separately. This worksheet is blank by design. Three examples cannot establish a model’s overall success rate.

## Share only what you can release

Keep passwords, unpublished structures and confidential data out of public prompts and repositories. Check permissions for any plugins. Archive the reviewed code, input data, dependency versions and test logs with a release identifier. A hosted app may change.

## A question for the next project

If several agents divide a larger task, such as dynamic docking with DFDD (Letter, reference 7), which decisions require a chemist’s review? Choose one decision and write down the evidence you would request before accepting it.
