# vector qdrant/vector.py
import os
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

QDRANT_URL = os.getenv("QDRANT_URL", "http://qdrant:6333")  # <— service name
COLLECTION = os.getenv("QDRANT_COLLECTION", "my_text_collection")

client = QdrantClient(url=QDRANT_URL)
model = SentenceTransformer("all-MiniLM-L6-v2")  # 384 dims

# Create collection if needed
if not client.collection_exists(COLLECTION):
    client.create_collection(
        collection_name=COLLECTION,
        vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
    )

sentences = [
    "I love programming in Python",
    "Qdrant is a vector database",
    "Machine learning is amazing",
    "FastAPI makes backend development easy",
]
embeddings = model.encode(sentences).tolist()

# Upsert
points = [
    models.PointStruct(id=i, vector=embeddings[i], payload={"text": sentences[i]})
    for i in range(len(sentences))
]
client.upsert(collection_name=COLLECTION, points=points)

# Query example
query = "I like fastapi more than frontend"
qvec = model.encode(query).tolist()

resp = client.query_points(
    collection_name=COLLECTION,
    query=qvec,
    limit=3,
    with_payload=True,
    with_vectors=False
)

print("Search results:")
for p in resp.points:
    print(p.id, p.score, p.payload.get("text"))
