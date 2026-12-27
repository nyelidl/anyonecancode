# Supporting Information

## Anyone Can Code: A Practical Guide to Vibe Coding in Computational Chemistry

Kowit Hengphasatporn\* and Yasuteru Shigeta  
Center for Computational Sciences, University of Tsukuba, 1-1-1 Tennodai, Tsukuba, Ibaraki 305-8577, Japan  
\*Correspondence: kowith@ccs.tsukuba.ac.jp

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

# S2. A conversation in eight prompts

## P1. Describe the task

Use your preferred language. Choose either version of each prompt. The examples expand the short prompts in Figure 1a. Begin with a conversation before deciding which program to build.

> I want to calculate molecular properties. Before writing code, ask me one question at a time about the input, the output and possible errors. Start with molar mass from SMILES strings. Summarize my answers and the units for me to check.

> 分子の性質を計算したいです。まず、SMILES からモル質量を求めたいです。コードを書く前に、入力、出力、想定されるエラーについて一つずつ質問してください。最後に、私の回答と単位をまとめてください。

Check that the input represents a chemical structure and that the requested molar mass is in g/mol. If you translate the instructions, check the chemical names, charges and units again.

## P2. Decide which species to keep

> Keep both ions of a salt by default. What should happen if a structure is invalid? Ask how to handle an unspecified stereocentre. Write one test for each decision.

> 塩は原則として両方のイオンを保持してください。構造が無効な場合はどう処理しますか。立体配置が指定されていない場合の扱いも私に確認し、各判断に対してテストを一つずつ提案してください。

Check your decisions against S4. For sodium acetate, the complete input has charge 0. Selecting acetate alone gives −1. An invalid row must remain visible in the output.

## Prepare the agent

A chat assistant such as ChatGPT, Claude or Gemini can draft the instructions. You can continue there or use a coding agent such as Codex, Claude Code, Gemini CLI, GitHub Copilot, Cursor or Google Antigravity. You only need one suitable tool.

Give the agent a separate working folder. Where supported, save the following rules as project instructions or a reusable skill. You can also paste them into the conversation. No plugin is required.

> Keep every row. Never invent stereochemistry or add a proton without an explicit instruction. Leave the supplied scripts, tests and reference data unchanged. Explain any proposed change to a chemical rule.

## P3. Prepare the coding prompt

> Combine our decisions and the specification below into one prompt for a coding agent that cannot see this conversation. Use Python 3.12 and RDKit 2026.09.3. List any unresolved questions. Wait for my review before writing code.

> これまでの決定事項と下の仕様をまとめ、この会話を知らないコーディングエージェント向けの指示文を作ってください。Python 3.12 と RDKit 2026.09.3 を使用します。未決定の項目を挙げ、私が確認するまでコードは書かないでください。

### Copy these requirements with P3

Define calculate_properties(smiles, strip_salts=False). Return a Python dictionary. Use the exact field names below so that the checker can read your results.

| Output field | Method or rule |
|---|---|
| Molecular Weight | Descriptors.MolWt. Report the molar mass in g/mol. |
| LogP | Crippen.MolLogP. This is a calculated estimate. |
| TPSA | rdMolDescriptors.CalcTPSA, in Å². |
| H-Bond Donors | rdMolDescriptors.CalcNumHBD |
| H-Bond Acceptors | rdMolDescriptors.CalcNumHBA |

Round the first three values to two decimal places. Return SMILES (original input), Canonical isomeric SMILES, Molecular Formula, Formal Charge, Fragments in input, Salt policy, Stereocentres and error.

Count fragments before selection. Keep all by default. When strip_salts is True and there are multiple fragments, keep the first fragment with the most heavy atoms. Preserve its charge. Set Salt policy to “input kept as given” or “largest fragment kept” as appropriate.

Use zero-based atom indices in the selected molecule and R, S or ? labels, such as 1S. Separate multiple centres with a semicolon. Use “none” if there are no centres. Return None for error on success. For invalid, empty or non-string input, return the original input and an error message without calculated descriptors.

## P4. Try one molecule

> Follow the reviewed specification. Write my_calculator.py. Explain each step before I run it. Test ethanol (CCO) under an if `__name__ == "__main__"` guard. Keep the calculation separate from file handling.

> 確認済みの仕様に従い、my_calculator.py を作成してください。実行前に各処理を説明し、直接実行したときだけエタノール（CCO）をテストしてください。計算とファイル処理は分けてください。

Review the chemical assumptions and save the response. Check for 46.07 g/mol. The supplied initial script is a teaching example. Your agent may generate different code.

## P5. Read the sample file

> Write my_batch.py. Import calculate_properties from my_calculator.py. Read the name and smiles columns in data/example_input.csv. Write my_output.csv in the original order. Keep invalid rows with an error message. Count successful and failed rows.

> my_batch.py を作り、my_calculator.py から calculate_properties を読み込んでください。data/example_input.csv の name 列と smiles 列を読み、元の順序で my_output.csv に保存してください。無効な行にもエラーを記録し、成功と失敗の件数を示してください。

Check for seven successful rows and one error. Ibuprofen must follow the invalid entry.

## P6. Trace an unexpected result

> Suppose sodium acetate gives −1 instead of 0. Which ions remain? Compare the input with the selected structure. Explain whether the rule or the implementation needs revision. Leave the reference values unchanged and wait for my approval.

> 酢酸ナトリウムの電荷が想定した 0 ではなく −1 になったとします。どのイオンが残っていますか。入力と選択後の構造を比較し、規則と実装のどちらを見直すべきか説明してください。参照値は変えず、私の確認を待ってください。

This is a hypothetical discrepancy. Check the fragment setting before changing the code.

## P7. Add a web interface

> Write my_app.py in Streamlit. Import the same function from my_calculator.py for single SMILES and CSV input. Show the selected species, charge, units and errors. Allow CSV download without saving uploads to disk.

> Streamlit で my_app.py を作ってください。SMILES の個別入力と CSV 入力に同じ計算関数を使い、選択した化学種、電荷、単位、エラーを表示してください。入力をディスクに保存せず、結果を CSV でダウンロードできるようにしてください。

Compare the single and batch outputs for the same structure and fragment setting.

## P8. Repeat the tests online

> Prepare a README and requirements.txt. Explain how to deploy from GitHub to Streamlit Community Cloud and repeat the checks online. List files to exclude. Do not publish anything.

> README と requirements.txt を作成し、GitHub から Streamlit Community Cloud に公開する方法と、公開後に同じテストを行う方法を説明してください。除外するファイルを示し、実際の公開は行わないでください。

Review sharing permissions before following the optional hosting exercise in S5.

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

# S5. Building and sharing the application

## Run the supplied Streamlit app

Use the local environment from S1. Run the following command from the folder containing README.md and open the local address printed in the terminal.

```
python -m streamlit run si/app.py
```

The app imports the revised function used in S3. If you built your own app in P7, use python -m streamlit run my_app.py instead. Keep the two projects separate.

### Table S2. Manual checks for the interface

| Action | Expected result |
|---|---|
| Enter CCO. | Ethanol gives 46.07 g/mol. |
| Enter CC(=O)[O-].[Na+] with fragment selection off. | The complete input gives 82.03 g/mol and charge 0. |
| Turn on the largest-fragment option. | Acetate gives 59.04 g/mol and charge −1. |
| Enter CC(=O)O. | Acetic acid gives 60.05 g/mol and charge 0. |
| Turn selection off. Upload data/example_input.csv in the batch tab. | Seven rows succeed. The invalid row remains visible and ibuprofen follows it. |

Download the table and compare each result with the same input in the single-molecule tab. Press Ctrl+C in the terminal to stop the server. Run the interface tests locally with the command below.

```
python scripts/check_interfaces.py
```

These checks use Streamlit’s test interface. They do not verify a public URL or a browser download.

## Optional hosting exercise

1. Include si/app.py, si/calculator_v2_validated.py and si/requirements.txt in a GitHub repository that you are allowed to share. Keep the si folder and exclude private files.
2. At https://share.streamlit.io/ select the repository, branch and entry file si/app.py. Use Python 3.12 if available. Review access settings and the installation log.
3. Repeat Table S2 at the hosted URL using public examples. Record the commit and any dependency changes. Ask a reader to confirm access.

Google Colab provides a temporary notebook session. A hosting service provides a link to the app. Hugging Face Spaces and Render are other hosting options with different setup requirements. Check current pricing, limits and privacy settings before sharing.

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