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
