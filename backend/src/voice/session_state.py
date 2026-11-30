from dataclasses import dataclass
from uuid import UUID

from src.schemas.chat import (
    ChatResponse,
    ConfirmationDetails
)


@dataclass
class VoiceSessionState:

    thread_id: UUID | None = None

    pending_confirmation: (
        ConfirmationDetails | None
    ) = None

    blocked: bool = False

    def update(
        self,
        result: ChatResponse
    ):

        self.thread_id = result.thread_id

        self.pending_confirmation = (
            result.confirmation
            if result.status == "awaiting_confirmation"
            else None
        )