from math import sqrt

from src.rag.embeddings import get_embeddings


def cosine_similarity(a, b):

    dot_product = sum(
        x * y for x, y in zip(a, b)
    )

    norm_a = sqrt(sum(x * x for x in a))

    norm_b = sqrt(sum(x * x for x in b))

    return dot_product / (norm_a * norm_b)


def main():

    embeddings = get_embeddings()

    query = "What time does the swimming pool close?"

    documents = [
        "The swimming pool closes at 8 PM.",
        "Guests must check out before 11 AM.",
        "Airport transportation is available."
    ]

    query_vector = embeddings.embed_query(query)

    document_vectors = embeddings.embed_documents(
        documents
    )

    print("\n--- EMBEDDING INFORMATION ---")

    print("Vector dimension:", len(query_vector))

    print("First 10 values:", query_vector[:10])

    print("Number of document vectors:", len(document_vectors))

    print("\n--- SIMILARITY SCORES ---")

    for document, vector in zip(
        documents, document_vectors
    ):

        score = cosine_similarity(
            query_vector,
            vector
        )

        print(f"\nDocument: {document}")
        print(f"Similarity: {score:.4f}")

    assert len(query_vector) == 384

    print("\nEmbedding verification completed!")


if __name__ == "__main__":
    main()