import chromadb
from sentence_transformers import SentenceTransformer
from chunking import create_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="employee_handbook",
    configuration={"hnsw": {"space": "cosine"}}
)

chunks = create_chunks("documents/sample.pdf")

for i, chunk in enumerate(chunks):

    embedding = model.encode(chunk["text"]).tolist()

    collection.upsert(
        ids=[f"chunk_{i}"],
        documents=[chunk["text"]],
        embeddings=[embedding],
        metadatas=[{"page": chunk["page"]}]
    )

print("Document ingestion completed.")
print("Total stored chunks:", collection.count())