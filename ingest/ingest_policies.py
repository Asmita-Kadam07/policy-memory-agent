from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from config import COLLECTION_NAME

client = QdrantClient(":memory:")
model = SentenceTransformer("all-MiniLM-L6-v2")

policies = [
    {
        "id": 1,
        "text": "Government will double farmer income by 2022.",
        "topic": "Agriculture",
        "year": 2018,
        "source": "Manifesto"
    },
    {
        "id": 2,
        "text": "Government is committed to improving farmer earnings.",
        "topic": "Agriculture",
        "year": 2020,
        "source": "Budget Speech"
    },
    {
        "id": 3,
        "text": "Government aims to support sustainable income growth for farmers.",
        "topic": "Agriculture",
        "year": 2023,
        "source": "Press Release"
    }
]

points = []

for p in policies:
    vector = model.encode(p["text"]).tolist()
    points.append(
        PointStruct(
            id=p["id"],
            vector=vector,
            payload={
                "text": p["text"],
                "topic": p["topic"],
                "year": p["year"],
                "source": p["source"]
            }
        )
    )

client.upsert(
    collection_name=COLLECTION_NAME,
    points=points
)

print("Policy memories ingested.")
