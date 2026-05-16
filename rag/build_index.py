import faiss
import numpy as np
import pandas as pd
from models.clip_encoder import CLIP_Encoder
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
df = pd.read_csv("data/processed/reports.csv")

encoder = CLIP_Encoder()

embeddings = []
texts = []

print("Encoding images...")

for i, row in df.iterrows():
    emb = encoder.encode(row["image_path"])
    embeddings.append(emb)
    texts.append(row["report"])

embeddings = np.array(embeddings).astype("float32")

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, "rag/index.faiss")

pd.DataFrame({"text": texts}).to_csv("rag/texts.csv", index=False)

print("RAG built successfully!")