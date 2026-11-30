import logging

from fastapi import (
    APIRouter,
    HTTPException,
    Response,
    status
)

from src.api.dependencies import CurrentGuest

from src.schemas.voice import VoiceSessionResponse

from src.services.voice_session_service import (
    VoiceSessionService
)


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/voice",
    tags=["Voice"]
)


@router.post(
    "/session",
    response_model=VoiceSessionResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "Voice session credentials issued"},
        401: {"description": "Authentication failed"},
        503: {"description": "Voice service unavailable"}
    }
)
def create_voice_session(
    guest_id: CurrentGuest,
    response: Response
) -> VoiceSessionResponse:

    # Tokens are credentials: never let a proxy or browser cache them.
    response.headers["Cache-Control"] = "no-store"

    try:

        service = VoiceSessionService()

        return service.create_session(guest_id)

    except Exception:

        logger.exception(
            "Failed to create voice session."
        )

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Voice service is unavailable."
        )
