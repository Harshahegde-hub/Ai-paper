import pandas as pd

# Load dataset
df = pd.read_csv("pcsk9_dataset.csv")

print("Original shape:", df.shape)

# Remove leakage column
df = df.drop(columns=["pactivity"])

# Remove constant columns
constant_cols = [col for col in df.columns if df[col].nunique() <= 1]
df = df.drop(columns=constant_cols)

print("After removing constants:", df.shape)

# Remove duplicate columns
df = df.loc[:, ~df.T.duplicated()]

print("After removing duplicates:", df.shape)

# Save clean file
df.to_csv("pcsk9_clean.csv", index=False)

print("Saved: pcsk9_clean.csv")