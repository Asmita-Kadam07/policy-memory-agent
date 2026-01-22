from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance
from config import COLLECTION_NAME, VECTOR_SIZE

client = QdrantClient(":memory:")

client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=VectorParams(
        size=VECTOR_SIZE,
        distance=Distance.COSINE
    )
)

print("Qdrant collection created.")
