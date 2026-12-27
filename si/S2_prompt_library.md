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
