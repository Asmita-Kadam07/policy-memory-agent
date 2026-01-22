from sentence_transformers import SentenceTransformer, util
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

topics = {
    "Agriculture": [
        "Double farmer income by 2022",
        "Support farmer income growth",
        "Sustainable agricultural earnings"
    ],
    "Education": [
        "Increase education budget by 20%",
        "Expand education funding",
        "Invest in education infrastructure"
    ]
}

for topic, texts in topics.items():
    emb = model.encode(texts)
    sims = [
        util.cos_sim(emb[i], emb[i+1]).item()
        for i in range(len(emb)-1)
    ]
    print(f"{topic} PSI: {np.mean(sims):.3f}")
