from langchain_core.documents import Document

from src.infrastructure.config import settings

from src.rag.vector_store import search_documents


class HotelRetriever:

    def __init__(self):

        self.top_k = settings.rag_top_k

        self.score_threshold = (
            settings.rag_score_threshold
        )

    def retrieve(
        self,
        query: str
    ) -> list[tuple[Document, float]]:

        results = search_documents(
            query=query,
            top_k=self.top_k
        )

        filtered_results = [
            (document, score)
            for document, score in results
            if score >= self.score_threshold
        ]

        return filtered_results