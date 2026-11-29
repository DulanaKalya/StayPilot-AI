from time import perf_counter

from src.rag.pipeline import RAGPipeline


def main():

    pipeline = RAGPipeline()

    print("\nStayPilot AI — RAG Assistant")

    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        try:

            start_time = perf_counter()

            result = pipeline.query(question)

            elapsed_time = (
                perf_counter() - start_time
            )

            print("\n--- ANSWER ---")

            print(result["answer"])

            print("\n--- RETRIEVED SOURCES ---")

            for source in result["retrieved_sources"]:

                print(
                    f"[{source['source_id']}] "
                    f"{source['filename']} — "
                    f"{source['section']} "
                    f"(Score: {source['score']})"
                )

            print(
                "\nRetrieved chunks:",
                result["retrieved_chunks"]
            )

            print(
                f"Response time: "
                f"{elapsed_time:.2f} seconds\n"
            )

        except Exception as error:

            print(
                f"\nError: {type(error).__name__}: "
                f"{error}\n"
            )


if __name__ == "__main__":
    main()
