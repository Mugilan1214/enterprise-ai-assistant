from sentence_transformers import SentenceTransformer, util
from chunking import create_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_documents(question, top_k=2, threshold=0.30):

    chunks = create_chunks("documents/sample.pdf")

    texts = []

    for chunk in chunks:
        texts.append(chunk["text"])

    document_embeddings = model.encode(texts)

    question_embedding = model.encode(question)

    scores = util.cos_sim(
        question_embedding,
        document_embeddings
    )

    results = []

    for i in range(len(chunks)):
        results.append({
            "text": chunks[i]["text"],
            "page": chunks[i]["page"],
            "score": scores[0][i].item()
        })

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    relevant_documents = []

    for document in results[:top_k]:

        if document["score"] >= threshold:
            relevant_documents.append(document)

    return relevant_documents


if __name__ == "__main__":

    question = input("Ask a question: ")

    documents = retrieve_documents(question)

    if not documents:
        print("Sufficient information is unavailable.")

    else:
        for document in documents:
            print("Page:", document["page"])
            print("Similarity:", document["score"])
            print("Text:", document["text"])