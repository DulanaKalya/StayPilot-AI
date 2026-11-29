import argparse

from time import perf_counter

from src.rag.document_loader import load_documents

from src.rag.text_splitter import split_documents

from src.rag.vector_store import (
    index_documents,
    get_qdrant_client
)

from src.infrastructure.config import settings


def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--rebuild",
        action="store_true",
        help="Rebuild the hotel knowledge collection."
    )

    args = parser.parse_args()

    start_time = perf_counter()

    print("\n--- KNOWLEDGE BASE INGESTION ---")

    documents = load_documents()

    print("Loaded documents:", len(documents))

    chunks = split_documents(documents)

    print("Generated chunks:", len(chunks))

    indexed_count = index_documents(
        chunks,
        rebuild=args.rebuild
    )

    client = get_qdrant_client()

    count = client.count(
        collection_name=settings.qdrant_collection,
        exact=True
    )

    elapsed_time = perf_counter() - start_time

    print("\n--- INGESTION SUMMARY ---")

    print("Documents:", len(documents))

    print("Chunks processed:", indexed_count)

    print("Collection points:", count.count)

    print("Collection:", settings.qdrant_collection)

    print(f"Elapsed time: {elapsed_time:.2f} seconds")

    print("\nKnowledge base ingestion completed!")


if __name__ == "__main__":
    main()