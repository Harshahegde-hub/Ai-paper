from chembl_webresource_client.new_client import new_client
import pandas as pd
import numpy as np

activity = new_client.activity

HMGCR_TARGET_ID = "CHEMBL1907601"

def extract_hmgcr_large():

    print("Extracting extended HMGCR dataset...")

    res = activity.filter(
        target_chembl_id=HMGCR_TARGET_ID,
        standard_type__in=["IC50","Ki","Kd"],   # More binding metrics
        standard_relation="=",
        organism="Homo sapiens",
        assay_type="B"
    ).only(
        "molecule_chembl_id",
        "canonical_smiles",
        "standard_type",
        "standard_value",
        "standard_units"
    )

    df = pd.DataFrame(res)

    print("Initial records:", len(df))

    # Keep only nM
    df = df[df["standard_units"] == "nM"]

    # Remove missing values
    df = df.dropna(subset=["canonical_smiles","standard_value"])

    df["standard_value"] = pd.to_numeric(df["standard_value"], errors="coerce")
    df = df.dropna(subset=["standard_value"])

    # Remove extreme outliers
    df = df[(df["standard_value"] > 0) & (df["standard_value"] < 1e7)]

    # Convert to pActivity
    df["pActivity"] = -np.log10(df["standard_value"] * 1e-9)

    # Remove duplicates by molecule
    df = df.sort_values("pActivity", ascending=False)
    df = df.drop_duplicates(subset="canonical_smiles")

    print("Final dataset size:", len(df))

    return df


hmgcr_df = extract_hmgcr_large()

hmgcr_df.to_csv("hmgcr_dataset_2k.csv", index=False)

print("Dataset saved.")