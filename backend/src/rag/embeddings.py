from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings

from src.infrastructure.config import settings


@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:

    model_kwargs = {
        "device": settings.embedding_device
    }

    if settings.hf_token:

        model_kwargs["token"] = (
            settings.hf_token.get_secret_value()
        )

    return HuggingFaceEmbeddings(
        model_name=settings.embedding_model,

        model_kwargs=model_kwargs,

        encode_kwargs={
            "normalize_embeddings": True,
            "batch_size": settings.embedding_batch_size
        }
    )