from langchain_core.documents import Document

from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

from src.infrastructure.llm import get_llm

from src.prompts.rag import RAG_SYSTEM_PROMPT

from src.rag.retriever import HotelRetriever


class RAGPipeline:

    def __init__(self):

        self.llm = get_llm()

        self.retriever = HotelRetriever()

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", RAG_SYSTEM_PROMPT),
            (
                "human",
                "Retrieved hotel knowledge:\n\n"
                "{context}\n\n"
                "Guest question:\n"
                "{question}"
            )
        ])

        self.chain = (
            self.prompt
            | self.llm
            | StrOutputParser()
        )

    @staticmethod
    def format_context(
        results: list[tuple[Document, float]]
    ) -> str:

        context_parts = []

        for index, (document, score) in enumerate(
            results,
            start=1
        ):

            filename = document.metadata.get(
                "filename",
                "Unknown"
            )

            section = document.metadata.get(
                "section",
                "General"
            )

            context_part = (
                f"Source [{index}]\n"
                f"Document: {filename}\n"
                f"Section: {section}\n"
                f"Content:\n"
                f"{document.page_content}"
            )

            context_parts.append(context_part)

        return "\n\n---\n\n".join(context_parts)

    @staticmethod
    def format_sources(
        results: list[tuple[Document, float]]
    ) -> list[dict]:

        sources = []

        for index, (document, score) in enumerate(
            results,
            start=1
        ):

            sources.append({
                "source_id": index,
                "chunk_id": document.id,
                "filename": document.metadata.get(
                    "filename"
                ),
                "section": document.metadata.get(
                    "section"
                ),
                "score": round(score, 4)
            })

        return sources

    def query(self, question: str) -> dict:

        question = question.strip()

        if not question:
            raise ValueError(
                "Question cannot be empty."
            )

        # Step 1: Retrieve relevant chunks.

        results = self.retriever.retrieve(question)

        # Step 2: Handle empty retrieval results.

        if not results:

            return {
                "answer": (
                    "I couldn't find sufficient information "
                    "in our hotel knowledge base. "
                    "Please contact reception for assistance."
                ),
                "retrieved_sources": [],
                "retrieved_chunks": 0
            }

        # Step 3: Prepare context.

        context = self.format_context(results)

        # Step 4: Generate answer.

        answer = self.chain.invoke({
            "context": context,
            "question": question
        })

        # Step 5: Prepare source metadata.

        sources = self.format_sources(results)

        return {
            "answer": answer,
            "retrieved_sources": sources,
            "retrieved_chunks": len(results)
        }
