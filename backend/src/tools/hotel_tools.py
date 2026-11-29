from datetime import date
from uuid import UUID

from langchain_core.tools import tool

from src.database.connection import SessionLocal

from src.database.repositories.room_repository import (
    RoomRepository
)

from src.services.reservation_service import (
    ReservationService
)

from src.services.guest_service import GuestService

from src.services.guest_request_service import (
    GuestRequestService
)


@tool
def get_room_types() -> list:
    """Retrieve all hotel room categories, nightly prices,
    guest capacities, descriptions and amenities."""

    with SessionLocal() as db:

        repository = RoomRepository(db)

        room_types = repository.get_all_room_types()

        return [
            {
                "room_type_id": room.id,
                "name": room.name,
                "description": room.description,
                "price_per_night": str(room.price_per_night),
                "currency": "USD",
                "max_guests": room.max_guests,
                "amenities": room.amenities
            }
            for room in room_types
        ]


@tool
def check_room_availability(
    check_in: str,
    check_out: str,
    num_guests: int,
    room_type: str | None = None
) -> dict:
    """Check available hotel rooms for the requested dates.

    Args:
        check_in: Check-in date in YYYY-MM-DD format.
        check_out: Check-out date in YYYY-MM-DD format.
        num_guests: Total number of guests.
        room_type: Optional room category name.

    Returns:
        Available room categories, prices and stay duration.
    """

    with SessionLocal() as db:

        service = ReservationService(db)

        return service.check_availability(
            check_in=date.fromisoformat(check_in),
            check_out=date.fromisoformat(check_out),
            num_guests=num_guests,
            room_type=room_type
        )


def build_hotel_tools(guest_id: UUID):

    @tool
    def get_my_profile() -> dict:
        """Retrieve the authenticated guest's profile."""

        with SessionLocal() as db:

            service = GuestService(db)

            return service.get_guest_by_id(guest_id)

    @tool
    def get_my_booking_history() -> dict:
        """Retrieve all reservations belonging to the
        authenticated guest, including booking statuses."""

        with SessionLocal() as db:

            service = GuestService(db)

            return service.get_booking_history(guest_id)

    @tool
    def get_my_reservation(
        booking_reference: str
    ) -> dict:
        """Retrieve details of a specific reservation
        belonging to the authenticated guest.

        Args:
            booking_reference: The hotel booking reference.
        """

        with SessionLocal() as db:

            service = ReservationService(db)

            return service.get_reservation(
                booking_reference=booking_reference,
                guest_id=guest_id
            )

    @tool
    def get_my_service_requests() -> dict:
        """Retrieve all hotel service requests and their
        current statuses for the authenticated guest."""

        with SessionLocal() as db:

            service = GuestRequestService(db)

            return service.get_guest_requests(guest_id)

    return [
        get_room_types,
        check_room_availability,
        get_my_profile,
        get_my_booking_history,
        get_my_reservation,
        get_my_service_requests
    ]
