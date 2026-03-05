from chembl_webresource_client.new_client import new_client
import pandas as pd

activity = new_client.activity
target_id = "CHEMBL240"

res = activity.filter(
    target_chembl_id=target_id,
    standard_type__in=["IC50","Ki","Kd","EC50"]
).only(
    "molecule_chembl_id",
    "canonical_smiles",
    "standard_type",
    "standard_value",
    "standard_units",
    "assay_description"
)

data = []

print("Starting extraction from ChEMBL...")

for i, record in enumerate(res):
    data.append(record)

    if i % 100 == 0:
        print(f"{i} records downloaded...")

df = pd.DataFrame(data)
print("Final records extracted:", len(df))

df.to_csv("pcsk9_raw.csv", index=False)
print("Saved file: pcsk9_raw1.csv")