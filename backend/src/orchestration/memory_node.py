import logging

from langgraph.runtime import Runtime

from src.orchestration.state import AgentState
from src.orchestration.context import AgentContext

from src.memory.long_term import GuestMemoryService


logger = logging.getLogger(__name__)


def guest_memory_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    guest_id = runtime.context.guest_id

    memory_service = GuestMemoryService()

    memory_notice = None

    preferences = {}

    memory_read_failed = False

    llm_calls = state["llm_calls"] + 1

    # Step 1: Extract and save preference changes.

    try:

        changes = memory_service.extract_preferences(
            state["user_message"]
        )

        if changes:

            memory_service.apply_changes(
                guest_id=guest_id,
                changes=changes
            )

            notices = []

            for change in changes:

                label = change.key.replace("_", " ")

                if change.operation == "set":

                    notices.append(
                        f"Saved {label}: {change.value}."
                    )

                else:

                    notices.append(
                        f"Cleared {label}."
                    )

            memory_notice = "\n".join(notices)

            logger.info(
                "Applied %d guest preference changes.",
                len(changes)
            )

    except Exception:

        logger.exception(
            "Preference extraction or update failed."
        )

    # Step 2: Load the latest preferences.

    try:

        preferences = memory_service.get_preferences(
            guest_id=guest_id
        )

    except Exception:

        logger.exception(
            "Guest preference retrieval failed."
        )

        memory_read_failed = True

    # Step 3: Update the shared graph state.

    return {
        "guest_preferences": preferences,

        "memory_notice": memory_notice,

        "memory_read_failed": memory_read_failed,

        "llm_calls": llm_calls
    }
