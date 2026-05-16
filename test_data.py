import pandas as pd

df = pd.read_csv("data/raw/mimic_cxr_aug_train.csv")

print(df.columns)
print(df.head())