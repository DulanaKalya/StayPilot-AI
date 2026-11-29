from datetime import date
from uuid import UUID, uuid4

from langchain_core.tools import tool

from src.database.connection import SessionLocal

from src.services.reservation_service import (
    ReservationService
)

from src.tools.hotel_tools import build_hotel_tools

from src.orchestration.state import PendingAction


def build_reservation_tools(
    guest_id: UUID,
    pending_actions: list[PendingAction]
):

    allowed_names = {
        "get_room_types",
        "check_room_availability",
        "get_my_booking_history",
        "get_my_reservation"
    }

    read_tools = [
        hotel_tool
        for hotel_tool in build_hotel_tools(guest_id)
        if hotel_tool.name in allowed_names
    ]

    @tool
    def prepare_reservation(
        room_type: str,
        check_in: str,
        check_out: str,
        num_guests: int
    ) -> dict:
        """Prepare a proposed room reservation without
        creating an actual booking.

        Use only when the guest explicitly requests
        to book a room and all required details are known.

        Args:
            room_type: Requested hotel room category.
            check_in: Check-in date in YYYY-MM-DD format.
            check_out: Checkout date in YYYY-MM-DD format.
            num_guests: Total number of guests.
        """

        if pending_actions:

            return {
                "status": "pending_action_exists",
                "message": (
                    "Resolve the existing proposal first."
                )
            }

        with SessionLocal() as db:

            service = ReservationService(db)

            availability = service.check_availability(
                check_in=date.fromisoformat(check_in),
                check_out=date.fromisoformat(check_out),
                num_guests=num_guests,
                room_type=room_type
            )

        options = availability["options"]

        if not options:

            return {
                "status": "unavailable",
                "message": (
                    "No matching rooms are available."
                )
            }

        option = options[0]

        total_price = str(option["total_price"])

        summary = (
            f"Room category: {option['room_type']}\n"
            f"Check-in: {check_in}\n"
            f"Checkout: {check_out}\n"
            f"Guests: {num_guests}\n"
            f"Nights: {availability['nights']}\n"
            f"Total price: USD {total_price}"
        )

        action: PendingAction = {
            "action_id": str(uuid4()),
            "action": "create_reservation",
            "arguments": {
                "room_type_id": option["room_type_id"],
                "check_in": check_in,
                "check_out": check_out,
                "num_guests": num_guests,
                "expected_total_price": total_price
            },
            "summary": summary
        }

        pending_actions.append(action)

        return {
            "status": "awaiting_confirmation",
            "proposal": summary,
            "message": (
                "Reservation proposal prepared. "
                "No booking has been created."
            )
        }

    @tool
    def prepare_cancellation(
        booking_reference: str
    ) -> dict:
        """Prepare cancellation of an existing confirmed
        reservation belonging to the authenticated guest.

        This tool does not cancel the reservation.

        Args:
            booking_reference: Existing booking reference.
        """

        if pending_actions:

            return {
                "status": "pending_action_exists",
                "message": (
                    "Resolve the existing proposal first."
                )
            }

        with SessionLocal() as db:

            service = ReservationService(db)

            reservation = service.get_reservation(
                booking_reference=booking_reference,
                guest_id=guest_id
            )

        if reservation["status"] != "confirmed":

            return {
                "status": "not_cancellable",
                "message": (
                    "Only confirmed reservations "
                    "can be cancelled."
                )
            }

        summary = (
            f"Cancel reservation: {booking_reference}\n"
            f"Current status: {reservation['status']}"
        )

        action: PendingAction = {
            "action_id": str(uuid4()),
            "action": "cancel_reservation",
            "arguments": {
                "booking_reference": booking_reference
            },
            "summary": summary
        }

        pending_actions.append(action)

        return {
            "status": "awaiting_confirmation",
            "proposal": summary,
            "message": (
                "Cancellation proposal prepared. "
                "The reservation has not been cancelled."
            )
        }

    return [
        *read_tools,
        prepare_reservation,
        prepare_cancellation
    ]
