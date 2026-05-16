import pandas as pd
import os

df = pd.read_csv("data/raw/mimic_cxr_aug_train.csv")

df = df[['image', 'text']].dropna().head(1000)

df.columns = ["image_path", "report"]

os.makedirs("data/processed", exist_ok=True)

df.to_csv("data/processed/reports.csv", index=False)

print("Clean dataset created:", len(df))