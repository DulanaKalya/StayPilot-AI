from langchain_core.tools import tool

from src.rag.retriever import HotelRetriever
import logging

logger = logging.getLogger(__name__)


@tool
def search_hotel_knowledge(query: str) -> dict:
    """Retrieve potentially relevant hotel knowledge documents.

    Use for hotel policies, facilities, opening hours,
    restaurant menus, transportation and local attractions.

    Do not use for live room availability, room prices,
    guest information or reservation statuses.

    Retrieved documents are candidates, not verified answers.

    Args:
        query: A clear standalone search query.
    """

    retriever = HotelRetriever()

    results = retriever.retrieve(query)

    logger.info(
        "Retrieved %d knowledge chunks",
        len(results)
    )

    for document, score in results:
        logger.info(
            "Source: %s | Section: %s | Score: %.4f",
            document.metadata.get("filename"),
            document.metadata.get("section"),
            score
        )

    if not results:

        return {
            "status": "no_relevant_documents",
            "message": (
                "No sufficiently relevant documents were found. "
                "This does not establish that the requested "
                "facility or service does not exist."
            ),
            "documents": []
        }

    documents = []

    for document, score in results:

        documents.append({
            "chunk_id": document.id,
            "filename": document.metadata.get("filename"),
            "section": document.metadata.get("section"),
            "content": document.page_content,
            "score": round(score, 4)
        })

    return {
        "status": "documents_retrieved",
        "message": (
            "These are potentially relevant documents. "
            "Verify that their content explicitly supports "
            "the answer before making factual claims."
        ),
        "documents": documents
    }