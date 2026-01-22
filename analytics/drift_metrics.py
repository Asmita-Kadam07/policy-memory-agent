from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

timeline = [
    "Government will double farmer income by 2022.",
    "Government is committed to improving farmer earnings.",
    "Government aims to support sustainable income growth for farmers."
]

embeddings = model.encode(timeline)

print("📉 Pairwise Drift:")
for i in range(len(embeddings) - 1):
    sim = util.cos_sim(embeddings[i], embeddings[i+1]).item()
    drift = 1 - sim
    print(f"{i} → {i+1} | Drift: {drift:.3f}")

origin_sim = util.cos_sim(embeddings[0], embeddings[-1]).item()
print(f"\n📉 Cumulative Drift: {1 - origin_sim:.3f}")
