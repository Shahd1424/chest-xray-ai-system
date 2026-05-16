import os
import pandas as pd

RAW_PATH = "data/raw"

rows = []

for root, dirs, files in os.walk(RAW_PATH):
    for file in files:
        if file.endswith(".txt"):
            path = os.path.join(root, file)

            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                text = f.read()

            rows.append({
                "image_path": path.replace(".txt", ".jpg"),
                "report": text
            })

df = pd.DataFrame(rows)

os.makedirs("data/processed", exist_ok=True)
df.to_csv("data/processed/reports.csv", index=False)

print("DONE: reports.csv created successfully!")