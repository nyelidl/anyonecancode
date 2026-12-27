# S1. Getting started

Build a calculator that reads a chemical structure, then extend it to a file and a web app. Begin with a result you can check by hand. Ethanol (CCO) should give 46.07 g/mol.

## Choose a starting point

To run the supplied examples, go to S3 after setup. No AI account is needed. To write your own program, follow P1–P8 in S2. The two routes use the same tests in S4.

| Section | What you will do |
|---|---|
| S2 | Turn a question into instructions for a coding agent. |
| S3 | Calculate one molar mass and process eight CSV rows. |
| S4 | Reproduce Figure 1c and explain Figure 2. |
| S5 | Check the Streamlit app and optionally share it. |
| S6 | Record versions, decisions and test results. |

## Run the notebook in Google Colab

Download the repository ZIP from GitHub and extract it. Open the folder containing README.md. At https://colab.research.google.com/ choose File → Upload notebook and open Anyone_Can_Code.ipynb. A CPU runtime is sufficient. Review each cell before running it. The notebook contains the scripts and data for S3–S4. Save your results before the temporary runtime ends. The web application in S5 runs separately.

## Or use Python on your computer

Open a terminal in the extracted folder containing README.md. Use Python 3.12. On macOS or Linux, run the following commands one at a time.

```
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r si/requirements.txt
```

In Windows PowerShell, use py -3.12 -m venv .venv and then .\.venv\Scripts\Activate.ps1 before the same installation command. Run all later commands from the folder containing README.md.
