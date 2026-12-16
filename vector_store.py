import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_collection(
    name="employee_handbook"
)


def retrieve_documents(question, top_k=2, threshold=0.30):

    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )

    relevant_documents = []

    for i in range(len(results["documents"][0])):

        score = 1 - results["distances"][0][i]

        if score >= threshold:

            relevant_documents.append({
                "text": results["documents"][0][i],
                "page": results["metadatas"][0][i]["page"],
                "score": score
            })

    return relevant_documents


if __name__ == "__main__":

    question = input("Ask a question: ")

    documents = retrieve_documents(question)

    if not documents:

        print("Sufficient information is unavailable.")

    else:

        for document in documents:

            print("Page:", document["page"])
            print("Similarity:", round(document["score"], 4))
            print("Text:", document["text"])
            print()