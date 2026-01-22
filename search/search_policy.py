from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from config import COLLECTION_NAME

client = QdrantClient(":memory:")
model = SentenceTransformer("all-MiniLM-L6-v2")

query = "farmer income support policies"
query_vector = model.encode(query).tolist()

results = client.search(
    collection_name=COLLECTION_NAME,
    query_vector=query_vector,
    limit=5
)

for r in results:
    print(f"{r.payload['year']} | {r.payload['source']}")
    print(r.payload["text"])
    print("-" * 40)
