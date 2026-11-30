from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict


PreferenceKey = Literal[
    "preferred_room_type",
    "preferred_meal_type",
    "preferred_floor",
    "preferred_language"
]


ALLOWED_PREFERENCES = {
    "preferred_room_type": {
        "Standard",
        "Deluxe",
        "Ocean View",
        "Family Suite",
        "Presidential Suite"
    },

    "preferred_meal_type": {
        "vegetarian",
        "vegan",
        "non_vegetarian",
        "no_preference"
    },

    "preferred_floor": {
        "low",
        "high",
        "no_preference"
    },

    "preferred_language": {
        "English",
        "Sinhala",
        "Tamil"
    }
}


class PreferenceChange(BaseModel):

    model_config = ConfigDict(extra="forbid")

    key: PreferenceKey

    operation: Literal["set", "remove"]

    value: str | None


class PreferencePatch(BaseModel):

    model_config = ConfigDict(extra="forbid")

    changes: list[PreferenceChange]


class GuestPreferencesResponse(BaseModel):

    guest_id: UUID

    preferences: dict[str, str]
