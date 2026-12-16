from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Employees receive 24 days of annual leave.",
    "Employees receive 12 days of sick leave.",
    "Office hours are 9 AM to 6 PM.",
    "Employees should never share their passwords."
]

document_embeddings = model.encode(documents)

question = input("Ask a question: ")

question_embedding = model.encode(question)

scores = util.cos_sim(question_embedding, document_embeddings)

results = []

for i in range(len(documents)):
    results.append({
        "text": documents[i],
        "score": scores[0][i].item()
    })

results.sort(key=lambda x: x["score"], reverse=True)

top_k = 2

relevant_documents = results[:top_k]

print("\nRetrieved Documents:")

for document in relevant_documents:
    print("Document:", document["text"])
    print("Similarity:", round(document["score"], 4))
    print()