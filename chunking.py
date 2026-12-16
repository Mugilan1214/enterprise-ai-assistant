import pymupdf


def create_chunks(pdf_path, chunk_size=300, chunk_overlap=50):
    chunks = []

    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    with pymupdf.open(pdf_path) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            for i in range(0, len(text), chunk_size - chunk_overlap):

                chunk = text[i:i + chunk_size]

                chunks.append({
                    "page": page_number,
                    "text": chunk
                })

    return chunks


if __name__ == "__main__":

    pdf_path = "documents/sample.pdf"

    chunks = create_chunks(pdf_path)

    for chunk in chunks:
        print("Page:", chunk["page"])
        print("Text:", chunk["text"])
        print("-" * 50)

    print("Total chunks:", len(chunks))