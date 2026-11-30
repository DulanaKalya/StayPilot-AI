from typing import Literal
from uuid import UUID

from langchain_core.tools import tool

from src.memory.episodic import EpisodicMemoryService


ServiceType = Literal[
    "housekeeping",
    "room_service",
    "amenities",
    "transport",
    "maintenance",
    "other"
]


def build_reservation_memory_tool(
    guest_id: UUID
):

    memory_service = EpisodicMemoryService()

    @tool
    def get_my_reservation_episodes(
        completed_stays_only: bool = False
    ) -> dict:
        """Retrieve the guest's recent reservation experiences.

        Use when the guest refers to previous bookings,
        previous stays, or asks what room they booked
        previously.

        Set completed_stays_only to true when specifically
        asking about completed hotel stays.
        """

        episodes = (
            memory_service.get_reservation_episodes(
                guest_id=guest_id,
                completed_stays_only=completed_stays_only
            )
        )

        return {
            "episode_count": len(episodes),
            "episodes": episodes
        }

    return get_my_reservation_episodes


def build_service_memory_tool(
    guest_id: UUID
):

    memory_service = EpisodicMemoryService()

    @tool
    def get_my_service_episodes(
        service_type: ServiceType | None = None
    ) -> dict:
        """Retrieve the guest's recent service experiences.

        Use when the guest refers to previous requests,
        asks for a service like last time, or asks about
        historical guest services.

        Optionally filter by service category.
        """

        episodes = (
            memory_service.get_service_episodes(
                guest_id=guest_id,
                service_type=service_type
            )
        )

        return {
            "episode_count": len(episodes),
            "episodes": episodes
        }

    return get_my_service_episodes
