import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import faiss
import numpy as np
import pandas as pd
from models.clip_encoder import CLIP_Encoder
from transformers import AutoTokenizer, AutoModelForCausalLM

df = pd.read_csv("rag/texts.csv")
index = faiss.read_index("rag/index.faiss")

encoder = CLIP_Encoder()

tokenizer = AutoTokenizer.from_pretrained("google/med-gemma-2b")
model = AutoModelForCausalLM.from_pretrained("google/med-gemma-2b")

def retrieve(image_path):
    q = encoder.encode(image_path).astype("float32")
    D, I = index.search(np.array([q]), k=3)
    return "\n".join(df.iloc[I[0]]["text"].tolist())

def answer(image_path, question):
    context = retrieve(image_path)

    prompt = f"""
    Context: {context}
    Question: {question}
    Answer in medical terms:
    """

    inputs = tokenizer(prompt, return_tensors="pt")
    output = model.generate(**inputs, max_new_tokens=100)

    return tokenizer.decode(output[0], skip_special_tokens=True)