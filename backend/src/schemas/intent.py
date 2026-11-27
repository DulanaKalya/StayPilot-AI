from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


class GuestIntent(BaseModel):

    model_config = ConfigDict(extra="forbid")

    intent: Literal[
        "reservation",
        "concierge",
        "guest_services",
        "general",
        "unknown"
    ] = Field(
        description="The primary intent of the user."
    )

    action: Literal[
        "check_availability",
        "create_reservation",
        "get_reservation",
        "cancel_reservation",
        "get_booking_history",
        "hotel_information",
        "local_information",
        "create_service_request",
        "get_service_request",
        "cancel_service_request",
        "get_guest_requests",
        "general_chat",
        "unknown"
    ] = Field(
        description="The specific operation requested."
    )

    room_type: Literal[
        "Standard",
        "Deluxe",
        "Ocean View",
        "Family Suite",
        "Presidential Suite"
    ] | None = Field(
        default=None,
        description="Requested room category."
    )

    num_guests: int | None = Field(
        default=None,
        gt=0,
        description="Number of guests."
    )

    check_in: date | None = Field(
        default=None,
        description="Check-in date in YYYY-MM-DD format."
    )

    check_out: date | None = Field(
        default=None,
        description="Check-out date in YYYY-MM-DD format."
    )

    booking_reference: str | None = Field(
        default=None,
        description="Existing booking reference."
    )

    service_type: Literal[
        "housekeeping",
        "room_service",
        "amenities",
        "transport",
        "maintenance",
        "other"
    ] | None = Field(
        default=None,
        description="Requested hotel service category."
    )

    description: str | None = Field(
        default=None,
        description="Details of the requested service."
    )
