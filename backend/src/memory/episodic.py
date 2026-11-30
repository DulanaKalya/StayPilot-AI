from uuid import UUID

from sqlalchemy import select

from src.database.connection import SessionLocal

from src.database.models import (
    Reservation,
    ServiceRequest,
    Room,
    RoomType
)


class EpisodicMemoryService:

    MAX_EPISODES = 5

    def get_reservation_episodes(
        self,
        guest_id: UUID,
        completed_stays_only: bool = False
    ) -> list[dict]:

        with SessionLocal() as db:

            statement = (
                select(
                    Reservation,
                    RoomType.name.label("room_type")
                )
                .join(
                    Room,
                    Reservation.room_id == Room.id
                )
                .join(
                    RoomType,
                    Room.room_type_id == RoomType.id
                )
                .where(
                    Reservation.guest_id == guest_id
                )
            )

            if completed_stays_only:

                statement = statement.where(
                    Reservation.status == "checked_out"
                )

            statement = (
                statement
                .order_by(
                    Reservation.created_at.desc(),
                    Reservation.id.desc()
                )
                .limit(self.MAX_EPISODES)
            )

            rows = db.execute(statement).all()

            episodes = []

            for reservation, room_type in rows:

                episodes.append({
                    "event_type": "reservation_created",

                    "timestamp": (
                        reservation.created_at.isoformat()
                    ),

                    "details": {
                        "booking_reference": (
                            reservation.booking_reference
                        ),

                        "room_type": room_type,

                        "check_in": (
                            reservation.check_in.isoformat()
                        ),

                        "check_out": (
                            reservation.check_out.isoformat()
                        ),

                        "num_guests": (
                            reservation.num_guests
                        ),

                        "current_status": (
                            reservation.status
                        )
                    }
                })

            return episodes

    def get_service_episodes(
        self,
        guest_id: UUID,
        service_type: str | None = None
    ) -> list[dict]:

        with SessionLocal() as db:

            statement = (
                select(
                    ServiceRequest,
                    Reservation.booking_reference
                )
                .join(
                    Reservation,
                    ServiceRequest.reservation_id
                    == Reservation.id
                )
                .where(
                    Reservation.guest_id == guest_id
                )
            )

            if service_type is not None:

                statement = statement.where(
                    ServiceRequest.service_type
                    == service_type
                )

            statement = (
                statement
                .order_by(
                    ServiceRequest.created_at.desc(),
                    ServiceRequest.id.desc()
                )
                .limit(self.MAX_EPISODES)
            )

            rows = db.execute(statement).all()

            episodes = []

            for request, booking_reference in rows:

                episodes.append({
                    "event_type": "service_request_submitted",

                    "timestamp": (
                        request.created_at.isoformat()
                    ),

                    "details": {
                        "request_id": str(request.id),

                        "booking_reference": (
                            booking_reference
                        ),

                        "service_type": (
                            request.service_type
                        ),

                        "description": (
                            request.description[:500]
                        ),

                        "current_status": (
                            request.status
                        )
                    }
                })

            return episodes
