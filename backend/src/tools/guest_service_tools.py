from datetime import date, datetime
from zoneinfo import ZoneInfo
from uuid import UUID, uuid4
from typing import Literal

from langchain_core.tools import tool

from src.database.connection import SessionLocal

from src.services.reservation_service import ReservationService

from src.services.guest_request_service import GuestRequestService

from src.tools.hotel_tools import build_hotel_tools

from src.orchestration.state import PendingAction


ServiceType = Literal[
    "housekeeping",
    "room_service",
    "amenities",
    "transport",
    "maintenance",
    "other"
]


def build_guest_service_tools(
    guest_id: UUID,
    pending_actions: list[PendingAction]
):

    allowed_names = {
        "get_my_booking_history",
        "get_my_service_requests"
    }

    read_tools = [
        hotel_tool
        for hotel_tool in build_hotel_tools(guest_id)
        if hotel_tool.name in allowed_names
    ]

    @tool
    def get_my_service_request(
        request_id: str
    ) -> dict:
        """Retrieve details and current status of a specific
        service request belonging to the authenticated guest.

        Args:
            request_id: UUID of the service request.
        """

        with SessionLocal() as db:

            service = GuestRequestService(db)

            return service.get_service_request(
                request_id=UUID(request_id),
                guest_id=guest_id
            )

    @tool
    def prepare_service_request(
        booking_reference: str,
        service_type: ServiceType,
        description: str
    ) -> dict:
        """Prepare a hotel service request without submitting it.

        Only use when the guest explicitly requests a service
        and has an active checked-in reservation.

        Args:
            booking_reference: Active reservation reference.
            service_type: Category of the requested service.
            description: Clear description of the guest's request.
        """

        if pending_actions:

            return {
                "status": "pending_action_exists",
                "message": (
                    "Resolve the existing proposal first."
                )
            }

        description = description.strip()

        if not description:

            return {
                "status": "invalid_description",
                "message": "A service description is required."
            }

        with SessionLocal() as db:

            service = ReservationService(db)

            reservation = service.get_reservation(
                booking_reference=booking_reference,
                guest_id=guest_id
            )

        today = datetime.now(
            ZoneInfo("Asia/Colombo")
        ).date()

        check_in = date.fromisoformat(
            str(reservation["check_in"])
        )

        check_out = date.fromisoformat(
            str(reservation["check_out"])
        )

        if (
            reservation["status"] != "checked_in"
            or not check_in <= today < check_out
        ):

            return {
                "status": "no_active_stay",
                "message": (
                    "Service requests require an active "
                    "checked-in reservation."
                )
            }

        summary = (
            f"Booking reference: {booking_reference}\n"
            f"Service type: {service_type}\n"
            f"Description: {description}"
        )

        action: PendingAction = {
            "action_id": str(uuid4()),
            "action": "create_service_request",

            "arguments": {
                "booking_reference": booking_reference,
                "service_type": service_type,
                "description": description
            },

            "summary": summary
        }

        pending_actions.append(action)

        return {
            "status": "awaiting_confirmation",
            "proposal": summary,
            "message": (
                "Service request prepared. "
                "No request has been submitted."
            )
        }

    @tool
    def prepare_service_request_cancellation(
        request_id: str
    ) -> dict:
        """Prepare cancellation of a pending service request.

        This tool does not actually cancel the request.

        Args:
            request_id: UUID of the service request.
        """

        if pending_actions:

            return {
                "status": "pending_action_exists",
                "message": (
                    "Resolve the existing proposal first."
                )
            }

        parsed_request_id = UUID(request_id)

        with SessionLocal() as db:

            service = GuestRequestService(db)

            request = service.get_service_request(
                request_id=parsed_request_id,
                guest_id=guest_id
            )

        if request["status"] != "pending":

            return {
                "status": "not_cancellable",
                "message": (
                    "Only pending service requests "
                    "can be cancelled."
                )
            }

        summary = (
            f"Cancel service request: {parsed_request_id}\n"
            f"Service type: {request['service_type']}\n"
            f"Description: {request['description']}\n"
            f"Current status: {request['status']}"
        )

        action: PendingAction = {
            "action_id": str(uuid4()),

            "action": "cancel_service_request",

            "arguments": {
                "request_id": str(parsed_request_id)
            },

            "summary": summary
        }

        pending_actions.append(action)

        return {
            "status": "awaiting_confirmation",
            "proposal": summary,
            "message": (
                "Cancellation proposal prepared. "
                "The service request has not been cancelled."
            )
        }

    return [
        *read_tools,
        get_my_service_request,
        prepare_service_request,
        prepare_service_request_cancellation
    ]
