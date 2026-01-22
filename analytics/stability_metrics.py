import numpy as np
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

texts = [
    "Government will double farmer income by 2022.",
    "Government is committed to improving farmer earnings.",
    "Government aims to support sustainable income growth for farmers."
]

embeddings = model.encode(texts)

sims = [
    util.cos_sim(embeddings[i], embeddings[i+1]).item()
    for i in range(len(embeddings) - 1)
]

PSI = np.mean(sims)
volatility = np.var(sims)

print(f"📊 Policy Stability Index (PSI): {PSI:.3f}")
print(f"📊 Volatility Score: {volatility:.4f}")
