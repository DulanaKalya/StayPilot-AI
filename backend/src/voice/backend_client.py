from uuid import UUID

import httpx

from src.infrastructure.config import settings
from src.schemas.chat import ChatResponse


class VoiceBackendError(RuntimeError):
    pass


class VoiceBackendClient:

    def __init__(self):

        if (
            not settings.demo_api_key
            or not settings.demo_api_key.get_secret_value()
        ):
            raise RuntimeError(
                "Demo backend API key is missing."
            )

        self.base_url = (
            settings.voice_backend_url.rstrip("/")
        )

        self.timeout = settings.voice_backend_timeout

        self.headers = {
            "X-API-Key": (
                settings.demo_api_key.get_secret_value()
            )
        }

    async def chat(
        self,
        message: str,
        thread_id: UUID | None = None
    ) -> ChatResponse:

        payload = {
            "message": message
        }

        if thread_id is not None:

            payload["thread_id"] = str(thread_id)

        try:

            async with httpx.AsyncClient(
                timeout=self.timeout,
                headers=self.headers
            ) as client:

                response = await client.post(

                    f"{self.base_url}/api/v1/chat",

                    json=payload
                )

                response.raise_for_status()

                return ChatResponse.model_validate(
                    response.json()
                )

        except Exception as error:

            raise VoiceBackendError(
                "Unable to obtain a verified backend response."
            ) from error
