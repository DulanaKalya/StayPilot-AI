from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings

from src.infrastructure.config import settings


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:

    return HuggingFaceEmbeddings(
        model_name=settings.embedding_model,

        model_kwargs={
            "device": settings.embedding_device
        },

        encode_kwargs={
            "normalize_embeddings": True,
            "batch_size": settings.embedding_batch_size
        }
    )