import logging

from contextlib import contextmanager
from functools import lru_cache
from typing import Any
from uuid import UUID

from langfuse import (
    Langfuse,
    propagate_attributes
)

from langfuse.langchain import CallbackHandler

from src.infrastructure.config import settings


logger = logging.getLogger(__name__)


def mask_trace_data(
    *,
    data: Any,
    **kwargs: Any
) -> Any:

    if settings.langfuse_capture_content:
        return data

    return "[REDACTED]" if data is not None else None


@lru_cache(maxsize=1)
def get_langfuse_client() -> Langfuse | None:

    if not settings.langfuse_enabled:
        return None

    if (
        not settings.langfuse_public_key

        or not settings.langfuse_secret_key

        or not settings.langfuse_secret_key.get_secret_value()
    ):

        logger.warning(
            "Langfuse credentials are missing."
        )

        return None

    return Langfuse(

        public_key=settings.langfuse_public_key,

        secret_key=(
            settings.langfuse_secret_key
            .get_secret_value()
        ),

        base_url=settings.langfuse_base_url,

        environment=settings.app_env,

        sample_rate=1.0,

        mask=mask_trace_data
    )


@contextmanager
def trace_graph_execution(
    config: dict,
    thread_id: UUID,
    operation: str
):

    client = get_langfuse_client()

    if client is None:

        yield config

        return

    with client.start_as_current_observation(

        name=f"staypilot.{operation}",

        as_type="span"

    ):

        with propagate_attributes(

            session_id=str(thread_id),

            tags=[
                "staypilot",
                operation
            ]

        ):

            handler = CallbackHandler()

            traced_config = {
                **config,

                "callbacks": [handler],

                "run_name": f"hotel_graph.{operation}"
            }

            yield traced_config


def shutdown_observability():

    client = get_langfuse_client()

    if client is not None:

        client.shutdown()

        logger.info(
            "Langfuse observability shut down."
        )
