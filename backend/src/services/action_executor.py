from datetime import date
from decimal import Decimal
from uuid import UUID

from src.database.connection import SessionLocal

from src.services.reservation_service import (
    ReservationService
)

from src.services.guest_request_service import (
    GuestRequestService
)

from src.orchestration.state import PendingAction


def execute_pending_action(
    guest_id: UUID,
    pending_action: PendingAction,
    *,
    approved: bool
) -> str:

    if approved is not True:

        raise ValueError(
            "Explicit approval is required."
        )

    action = pending_action["action"]

    arguments = pending_action["arguments"]

    action_id = UUID(
        pending_action["action_id"]
    )

    with SessionLocal() as db:

        reservation_service = ReservationService(db)

        guest_request_service = GuestRequestService(db)

        if action == "create_reservation":

            result = reservation_service.create_reservation(
                guest_id=guest_id,

                room_type_id=arguments["room_type_id"],

                check_in=date.fromisoformat(
                    arguments["check_in"]
                ),

                check_out=date.fromisoformat(
                    arguments["check_out"]
                ),

                num_guests=arguments["num_guests"],

                request_id=action_id,

                expected_total_price=Decimal(
                    arguments["expected_total_price"]
                ),

                confirmed=True
            )

            return (
                "Your reservation has been confirmed.\n"
                f"Booking reference: "
                f"{result['booking_reference']}"
            )

        elif action == "cancel_reservation":

            reservation_service.cancel_reservation(
                booking_reference=arguments[
                    "booking_reference"
                ],

                guest_id=guest_id,

                confirmed=True
            )

            return (
                "Your reservation has been cancelled.\n"
                f"Booking reference: "
                f"{arguments['booking_reference']}"
            )

        elif action == "create_service_request":

            result = (
                guest_request_service.create_service_request(
                    guest_id=guest_id,

                    booking_reference=arguments[
                        "booking_reference"
                    ],

                    service_type=arguments[
                        "service_type"
                    ],

                    description=arguments[
                        "description"
                    ],

                    request_id=action_id,

                    confirmed=True
                )
            )

            return (
                "Your service request has been submitted.\n"
                f"Request ID: {action_id}\n"
                "The hotel staff will need to process "
                "the request."
            )

        elif action == "cancel_service_request":

            request_id = UUID(
                arguments["request_id"]
            )

            guest_request_service.cancel_service_request(
                request_id=request_id,

                guest_id=guest_id,

                confirmed=True
            )

            return (
                "Your service request has been cancelled.\n"
                f"Request ID: {request_id}"
            )

        else:

            raise ValueError(
                "Unsupported pending action."
            )
