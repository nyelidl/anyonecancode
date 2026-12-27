# Anyone Can Code: A Practical Guide to Vibe Coding in Computational Chemistry

Kowit Hengphasatporn and Yasuteru Shigeta  
Center for Computational Sciences, University of Tsukuba  
Correspondence: kowith@ccs.tsukuba.ac.jp

## Start with one molecule

Build a molecular property calculator, test it on a CSV file and reuse the same function in a Streamlit app. The final exercise measures two distances in the crystal structure of dorzolamide bound to human carbonic anhydrase II (PDB 4M2U).

### Run the notebook

Download [Anyone_Can_Code.ipynb](Anyone_Can_Code.ipynb) and upload it to [Google Colab](https://colab.research.google.com/). A CPU runtime is sufficient. The notebook contains the example scripts and data. No AI account is needed for these examples.

### Build your own version

Follow the [tutorial](Supporting_Information.md) or open Tutorial.html after downloading the repository. Start with the [English and Japanese prompts](si/S2_prompt_library.md). Keep your code separate from the reference scripts.

![Eight prompts, alanine stereochemistry and the outcomes of 57 checks](Figure1_Final.png)

### Run the web app locally

Extract the repository and open a terminal in the directory containing this README. With Python 3.12, create and activate a virtual environment following [S1](si/S1_getting_started.md). Then run

```sh
python -m pip install -r si/requirements.txt
python -m streamlit run si/app.py
```

Try CCO for ethanol (46.07 g/mol). Upload [example_input.csv](data/example_input.csv) in the batch tab. Seven rows should succeed and one invalid row should remain visible. See [S5](si/S5_webapp_and_deployment.md) for deployment.

### Reproduce the checks

```sh
python scripts/validate_calculator.py si/calculator_v2_validated.py
python scripts/check_interfaces.py
python scripts/check_4m2u.py
```

The revised teaching script passes 57 checks. The initial script deliberately fails 17 checks and returns exit status 1. See [S4](si/S4_scientific_validation.md) for the definitions and checks/ for the recorded outputs. These counts describe two teaching scripts, not AI model performance.

![Planning a docking workflow and checking one function](Figure2_Final.png)

The [coordinate excerpt](data/4m2u_sites.pdb) contains only zinc and dorzolamide from [PDB 4M2U](https://doi.org/10.2210/pdb4M2U/pdb). The exercise measures crystal distances without running docking. See [Anyone Can Dock](https://doi.org/10.1186/s13321-026-01306-2) for the underlying study.

## Three separate code generations (Table S3)

See [Section S6](si/S6_reproducibility.md) and download the [prompt, first responses, scripts and validation logs](Table_S3_Three_Runs.zip). These three runs are separate from the two teaching scripts in Figure 1c.
