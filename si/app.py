"""Streamlit interface for the validated molecular property calculator (P7).

Run locally:
    python -m streamlit run si/app.py

The calculation itself lives in calculator_v2_validated.py and is imported,
not copied. If you change the chemistry, change it there, re-run the
validation harness, and this app picks up the validated version.
"""
import io
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from calculator_v2_validated import calculate_properties  # noqa: E402

st.set_page_config(page_title="Molecular Property Calculator", page_icon="⚗️")

st.title("Molecular Property Calculator")
st.caption(
    "Built as the worked example for *Anyone Can Code*. "
    "Properties are computed with RDKit; see the Supporting Information "
    "for the validation set these results are checked against."
)

strip = st.sidebar.checkbox(
    "Keep only the fragment with the most heavy atoms",
    value=False,
    help="Off by default. Sodium acetate reports MW 82.03 with this off and "
         "59.04 with it on (acetate, charge -1). No proton is added. Whichever you choose, the setting is recorded in "
         "the results table.",
)

single, batch = st.tabs(["Single molecule", "Batch from CSV"])

with single:
    smiles = st.text_input("SMILES", value="CCO")
    if smiles:
        result = calculate_properties(smiles, strip_salts=strip)
        if result.get("error"):
            st.error(f"Could not process this input: {result['error']}")
        else:
            left, right = st.columns(2)
            left.metric("Molar mass (g/mol)", result["Molecular Weight"])
            left.metric("RDKit LogP estimate", result["LogP"])
            left.metric("TPSA (Å²)", result["TPSA"])
            right.metric("H-bond donors", result["H-Bond Donors"])
            right.metric("H-bond acceptors", result["H-Bond Acceptors"])
            right.metric("Formal charge", result["Formal Charge"])

            if result["Stereocentres"] != "none":
                unassigned = "?" in result["Stereocentres"]
                msg = f"Stereocentres: {result['Stereocentres']}"
                st.warning(msg + " — configuration not specified in the input"
                           if unassigned else msg)
            if result["Fragments in input"] > 1:
                st.info(
                    f"{result['Fragments in input']} fragments in the input. "
                    f"Salt policy: {result['Salt policy']}."
                )
            with st.expander("All reported fields"):
                st.json(result)

with batch:
    st.write("Upload a CSV with a `smiles` column. A `name` column is used if present.")
    upload = st.file_uploader("CSV file", type="csv")
    if upload is not None:
        try:
            frame = pd.read_csv(upload, dtype=str, keep_default_na=False)
        except (ValueError, UnicodeError) as exc:
            st.error(f"Please check the CSV file: {exc}")
            st.stop()
        if frame.empty:
            st.error("Please include at least one data row.")
            st.stop()
        col = next((c for c in frame.columns if c.lower() == "smiles"), None)
        if col is None:
            st.error("No 'smiles' column found in this file.")
        else:
            name_col = next((c for c in frame.columns if c.lower() == "name"), None)
            rows = []
            for _, row in frame.iterrows():
                out = calculate_properties(row[col], strip_salts=strip)
                out["name"] = row[name_col] if name_col else ""
                rows.append(out)
            results = pd.DataFrame(rows)

            failed = int(results["error"].notna().sum())
            st.success(f"{len(results) - failed} processed, {failed} failed.")
            if failed:
                st.caption("Failed rows are kept in the table with the reason recorded.")
            st.dataframe(results, width="stretch")

            buffer = io.StringIO()
            results.to_csv(buffer, index=False)
            st.download_button(
                "Download results as CSV",
                buffer.getvalue(),
                file_name="properties.csv",
                mime="text/csv",
            )
