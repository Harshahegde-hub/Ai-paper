import pandas as pd

old = pd.read_csv("hmgcr_dataset.csv")
new = pd.read_csv("hmgcr_dataset_fixed.csv")

print(old.iloc[0, -10:])
print(new.iloc[0, -10:])