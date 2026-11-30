import logging

from fastapi import APIRouter, HTTPException

from groq import RateLimitError, APIError

from src.api.dependencies import CurrentGuest

from src.schemas.chat import (
    ChatRequest,
    ChatResponse,
    ConfirmationRequest
)

from typing import Annotated

from fastapi import Depends, Request

from src.services.graph_chat_service import (
    GraphChatService,
    ConfirmationNotFound,
    ConfirmationConflict
)

def get_graph_chat_service(
    request: Request
) -> GraphChatService:

    return request.app.state.graph_chat_service


GraphService = Annotated[
    GraphChatService,
    Depends(get_graph_chat_service)
]


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "",
    response_model=ChatResponse
)
def chat(
    payload: ChatRequest,
    guest_id: CurrentGuest,
    service: GraphService
):

    message = payload.message.strip()

    if not message:

        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:

        return service.chat(
            guest_id=guest_id,
            message=message,
            thread_id=payload.thread_id
        )

    except RateLimitError:

        raise HTTPException(
            status_code=429,
            detail="LLM rate limit exceeded. Please try again."
        )

    except APIError:

        raise HTTPException(
            status_code=502,
            detail="LLM provider is unavailable."
        )

    except ConfirmationNotFound:

        raise HTTPException(
            status_code=404,
            detail="Conversation not found."
        )

    except ConfirmationConflict as error:

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except Exception:

        logger.exception(
            "Chat graph execution failed."
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to process the chat request."
        )


@router.post(
    "/confirm",
    response_model=ChatResponse
)
def confirm(
    payload: ConfirmationRequest,
    guest_id: CurrentGuest,
    service: GraphService
):

    try:

        return service.confirm(
            guest_id=guest_id,
            thread_id=payload.thread_id,
            action_id=payload.action_id,
            approved=payload.approved
        )

    except ConfirmationNotFound:

        raise HTTPException(
            status_code=404,
            detail="Confirmation not found."
        )

    except ConfirmationConflict as error:

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except Exception:

        logger.exception(
            "Confirmation execution failed."
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Unable to verify the operation result. "
                "Check its current status before retrying."
            )
        )
