from fastapi import APIRouter

from src.api.dependencies import (
    DatabaseSession,
    CurrentGuest
)

from src.api.errors import call_service

from src.schemas.guest import (
    GuestCreate,
    GuestUpdate
)

from src.services.guest_service import GuestService

from src.memory.long_term import GuestMemoryService

from src.schemas.memory import GuestPreferencesResponse


router = APIRouter(
    prefix="/guests",
    tags=["Guests"]
)


@router.post("", status_code=201)
def create_guest(
    payload: GuestCreate,
    db: DatabaseSession,
    guest_id: CurrentGuest
):

    service = GuestService(db)

    return call_service(
        service.create_guest,
        **payload.model_dump()
    )


@router.get("/me")
def get_current_guest_details(
    db: DatabaseSession,
    guest_id: CurrentGuest
):

    service = GuestService(db)

    return call_service(
        service.get_guest_by_id,
        guest_id,
        error_status=404
    )


@router.get(
    "/me/preferences",
    response_model=GuestPreferencesResponse
)
def get_my_preferences(
    guest_id: CurrentGuest
) -> GuestPreferencesResponse:

    memory_service = GuestMemoryService()

    preferences = memory_service.get_preferences(
        guest_id=guest_id
    )

    return GuestPreferencesResponse(
        guest_id=guest_id,
        preferences=preferences
    )


@router.patch("/me")
def update_guest(
    payload: GuestUpdate,
    db: DatabaseSession,
    guest_id: CurrentGuest
):

    service = GuestService(db)

    return call_service(
        service.update_guest,
        guest_id=guest_id,
        **payload.model_dump(exclude_unset=True)
    )
