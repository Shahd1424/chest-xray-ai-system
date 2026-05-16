import os
import pandas as pd
from PIL import Image

RAW_PATH = "data/raw"
OUT_PATH = "data/processed"

MAX_SAMPLES = 3000   

rows = []

count = 0

for root, dirs, files in os.walk(RAW_PATH):
    for file in files:

        if file.endswith(".jpg") or file.endswith(".png"):
            img_path = os.path.join(root, file)

            # fake mapping to report (from csv if exists later)
            report_path = img_path.replace(".jpg", ".txt").replace(".png", ".txt")

            if os.path.exists(report_path):
                with open(report_path, "r", errors="ignore") as f:
                    report = f.read()

                rows.append({
                    "image_path": img_path,
                    "report": report
                })

                count += 1

            if count >= MAX_SAMPLES:
                break

    if count >= MAX_SAMPLES:
        break


os.makedirs(OUT_PATH, exist_ok=True)

df = pd.DataFrame(rows)
df.to_csv(f"{OUT_PATH}/reports.csv", index=False)

print(f"Done! Samples used: {len(df)}")