from collections import Counter

from src.rag.document_loader import load_documents

from src.rag.text_splitter import split_documents


def main():

    documents = load_documents()

    print("\n--- LOADED DOCUMENTS ---")

    for document in documents:

        print(
            f"{document.metadata['filename']}: "
            f"{len(document.page_content)} characters"
        )

    print(f"\nTotal documents: {len(documents)}")

    chunks = split_documents(documents)

    assert chunks, "No chunks generated."

    print("\n--- CHUNK STATISTICS ---")

    lengths = [
        len(chunk.page_content)
        for chunk in chunks
    ]

    print("Total chunks:", len(chunks))

    print("Minimum chunk length:", min(lengths))

    print("Maximum chunk length:", max(lengths))

    print(
        "Average chunk length:",
        round(sum(lengths) / len(lengths), 2)
    )

    print("\n--- CHUNKS PER DOCUMENT ---")

    distribution = Counter(
        chunk.metadata["filename"]
        for chunk in chunks
    )

    for filename, count in distribution.items():

        print(f"{filename}: {count}")

    print("\n--- SAMPLE CHUNKS ---")

    for chunk in chunks[:5]:

        print("\n" + "=" * 60)

        print("ID:", chunk.id)

        print("Metadata:", chunk.metadata)

        print("\nContent:\n")

        print(chunk.page_content)

    # Verify chunk IDs are unique.

    chunk_ids = [
        chunk.id for chunk in chunks
    ]

    assert len(chunk_ids) == len(set(chunk_ids))

    # Verify that every chunk has source metadata.

    assert all(
        chunk.metadata.get("source")
        for chunk in chunks
    )

    # Verify that there are no empty chunks.

    assert all(
        chunk.page_content.strip()
        for chunk in chunks
    )

    # Verify deterministic chunk IDs.

    repeated_chunks = split_documents(documents)

    assert chunk_ids == [
        chunk.id for chunk in repeated_chunks
    ]

    print("\nAll chunking checks passed!")


if __name__ == "__main__":
    main()
