from src.rag.vector_store import search_documents


def main():

    print("\nStayPilot AI — Semantic Search")

    print("Type 'exit' to quit.\n")

    while True:

        query = input("Search query: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        results = search_documents(
            query=query,
            top_k=4
        )

        print("\n--- RETRIEVAL RESULTS ---")

        for rank, (document, score) in enumerate(
            results,
            start=1
        ):

            print("\n" + "=" * 60)

            print("Rank:", rank)

            print(f"Score: {score:.4f}")

            print(
                "Source:",
                document.metadata["filename"]
            )

            print(
                "Section:",
                document.metadata.get("section")
            )

            print("\nContent:\n")

            print(document.page_content)


if __name__ == "__main__":
    main()