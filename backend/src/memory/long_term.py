from functools import lru_cache
from uuid import UUID

from sqlalchemy import select, delete, func
from sqlalchemy.dialects.postgresql import insert

from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from src.infrastructure.llm import get_llm

from src.database.connection import SessionLocal
from src.database.models.guest_preference import (
    GuestPreference
)

from src.schemas.memory import (
    PreferencePatch,
    PreferenceChange,
    ALLOWED_PREFERENCES
)

from src.prompts.memory import (
    MEMORY_EXTRACTION_PROMPT
)


@lru_cache(maxsize=1)
def get_memory_extractor():

    return get_llm().with_structured_output(
        PreferencePatch,
        method="json_schema"
    )


class GuestMemoryService:

    def extract_preferences(
        self,
        message: str
    ) -> list[PreferenceChange]:

        extractor = get_memory_extractor()

        result = extractor.invoke([
            SystemMessage(
                content=MEMORY_EXTRACTION_PROMPT
            ),
            HumanMessage(content=message)
        ])

        return result.changes

    @staticmethod
    def validate_changes(
        changes: list[PreferenceChange]
    ):

        seen = set()

        for change in changes:

            if change.key in seen:

                raise ValueError(
                    "Duplicate preference change."
                )

            seen.add(change.key)

            if change.operation == "set":

                allowed = ALLOWED_PREFERENCES[
                    change.key
                ]

                if change.value not in allowed:

                    raise ValueError(
                        "Unsupported preference value."
                    )

            elif change.value is not None:

                raise ValueError(
                    "Remove operations require a null value."
                )

    def apply_changes(
        self,
        guest_id: UUID,
        changes: list[PreferenceChange]
    ):

        self.validate_changes(changes)

        # Commit all changes together.
        # Roll back if any operation fails.

        with SessionLocal.begin() as db:

            for change in changes:

                if change.operation == "remove":

                    statement = delete(
                        GuestPreference
                    ).where(
                        GuestPreference.guest_id == guest_id,
                        GuestPreference.key == change.key
                    )

                else:

                    statement = insert(
                        GuestPreference
                    ).values(
                        guest_id=guest_id,
                        key=change.key,
                        value=change.value
                    )

                    statement = (
                        statement.on_conflict_do_update(
                            index_elements=[
                                GuestPreference.guest_id,
                                GuestPreference.key
                            ],
                            set_={
                                "value": change.value,
                                "updated_at": func.now()
                            }
                        )
                    )

                db.execute(statement)

    def get_preferences(
        self,
        guest_id: UUID
    ) -> dict[str, str]:

        with SessionLocal() as db:

            statement = select(
                GuestPreference.key,
                GuestPreference.value
            ).where(
                GuestPreference.guest_id == guest_id
            )

            rows = db.execute(statement).all()

            return {
                key: value
                for key, value in rows
            }
