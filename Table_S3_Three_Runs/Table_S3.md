**Table S3. Checklist results for three separately generated molecular property calculators.**

| Record | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Tool | OpenAI Codex | OpenAI Codex | OpenAI Codex |
| Date | 27 Dec 2026 | 27 Dec 2026 | 27 Dec 2026 |
| Prompt and files | P3 requirements + P4, Final SI | P3 requirements + P4, Final SI | P3 requirements + P4, Final SI |
| Python / RDKit | 3.12.16 / 2026.09.3 | 3.12.16 / 2026.09.3 | 3.12.16 / 2026.09.3 |
| L1 Execution | 8/8 | 8/8 | 8/8 |
| L2 Invalid input | 4/4 | 4/4 | 4/4 |
| L3 Numerical agreement | 24/24 | 24/24 | 24/24 |
| L4 Chemical checks | 13/13 | 13/13 | 13/13 |
| L5 Repeatability | 8/8 | 8/8 | 8/8 |
| Total | 57/57 | 57/57 | 57/57 |
| First failure | None | None | None |
| Repair | None | None | None |

We supplied the same English specification (P3) and coding prompt (P4) to three Codex agents in separate contexts with the same inherited model setting. The exact model snapshot and sampling parameters were unavailable. We tested each first response without editing the code. All three scripts passed all 57 checks in Table S1. These results describe the supplied test cases and do not estimate a general success rate. Figure 1c compares two separate teaching scripts.
