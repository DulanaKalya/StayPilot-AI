from typing import Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StrictBool
)

from src.orchestration.state import ActionName


class ChatRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    message: str = Field(
        min_length=1,
        max_length=2000
    )

    thread_id: UUID | None = None


class ConfirmationDetails(BaseModel):

    action_id: UUID

    action: ActionName

    summary: str


class ChatResponse(BaseModel):

    thread_id: UUID

    status: Literal[
        "completed",
        "awaiting_confirmation"
    ]

    response: str

    confirmation: ConfirmationDetails | None = None

    llm_calls: int = 0


class ConfirmationRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    thread_id: UUID

    action_id: UUID

    approved: StrictBool
