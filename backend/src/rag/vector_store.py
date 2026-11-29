from functools import lru_cache

from qdrant_client import QdrantClient, models

from langchain_core.documents import Document

from src.infrastructure.config import settings

from src.rag.embeddings import get_embeddings


@lru_cache(maxsize=1)
def get_qdrant_client() -> QdrantClient:

    return QdrantClient(
        url=settings.qdrant_url,
        timeout=30
    )


def ensure_collection(vector_size: int):

    client = get_qdrant_client()

    collection_name = settings.qdrant_collection

    if not client.collection_exists(collection_name):

        client.create_collection(
            collection_name=collection_name,

            vectors_config=models.VectorParams(
                size=vector_size,
                distance=models.Distance.COSINE
            )
        )

        print(f"Collection created: {collection_name}")

    else:

        info = client.get_collection(
            collection_name
        )

        config = info.config.params.vectors

        if (
            not isinstance(config, models.VectorParams)
            or config.size != vector_size
            or config.distance != models.Distance.COSINE
        ):
            raise ValueError(
                "Existing collection has an incompatible "
                "vector configuration."
            )

        print(f"Collection already exists: {collection_name}")


def index_documents(
    chunks: list[Document],
    rebuild: bool = False
):

    if not chunks:
        raise ValueError("No chunks provided.")

    client = get_qdrant_client()

    embeddings = get_embeddings()

    # Generate embeddings in batches.

    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    vectors = embeddings.embed_documents(texts)

    vector_size = len(vectors[0])

    collection_name = settings.qdrant_collection

    # Rebuild only when explicitly requested.

    if rebuild and client.collection_exists(
        collection_name
    ):

        client.delete_collection(
            collection_name
        )

        print("Previous knowledge collection deleted.")

    ensure_collection(vector_size)

    points = []

    for chunk, vector in zip(chunks, vectors):

        points.append(
            models.PointStruct(
                id=chunk.id,
                vector=vector,
                payload={
                    "page_content": chunk.page_content,
                    "metadata": chunk.metadata,
                    "embedding_model": settings.embedding_model
                }
            )
        )

    # Insert or update points in batches.

    batch_size = 64

    for start in range(0, len(points), batch_size):

        batch = points[start:start + batch_size]

        client.upsert(
            collection_name=collection_name,
            points=batch,
            wait=True
        )

        print(f"Indexed batch: {len(batch)} points")

    return len(points)


def search_documents(
    query: str,
    top_k: int | None = None
) -> list[tuple[Document, float]]:

    query = query.strip()

    if not query:
        raise ValueError("Search query cannot be empty.")

    if top_k is None:
        top_k = settings.rag_top_k

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    client = get_qdrant_client()

    embeddings = get_embeddings()

    query_vector = embeddings.embed_query(query)

    response = client.query_points(
        collection_name=settings.qdrant_collection,

        query=query_vector,

        limit=top_k,

        with_payload=True,

        with_vectors=False,

        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="embedding_model",
                    match=models.MatchValue(
                        value=settings.embedding_model
                    )
                )
            ]
        )
    )

    results = []

    for point in response.points:

        payload = point.payload or {}

        document = Document(
            id=str(point.id),

            page_content=payload["page_content"],

            metadata=payload["metadata"]
        )

        results.append(
            (document, point.score)
        )

    return results
