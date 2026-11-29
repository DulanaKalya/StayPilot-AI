from langgraph.runtime import Runtime

from src.orchestration.state import (
    AgentState,
    PendingAction
)

from src.orchestration.context import AgentContext

from src.services.tool_chat_service import ToolChatService

from src.tools.reservation_tools import (
    build_reservation_tools
)

from src.prompts.reservation import (
    RESERVATION_SYSTEM_PROMPT
)


def reservation_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    guest_id = runtime.context.guest_id

    # Do not replace an unresolved proposal.

    if state["pending_action"] is not None:

        return {
            "agent_results": [
                {
                    "agent": "reservation",
                    "answer": (
                        "Please resolve the existing "
                        "pending operation first."
                    )
                }
            ]
        }

    pending_actions: list[PendingAction] = []

    tools = build_reservation_tools(
        guest_id=guest_id,
        pending_actions=pending_actions
    )

    service = ToolChatService(
        guest_id=guest_id,
        tools=tools,
        system_prompt=RESERVATION_SYSTEM_PROMPT
    )

    answer = service.chat(
        state["user_message"]
    )

    pending_action = (
        pending_actions[0]
        if pending_actions
        else None
    )

    # Use the trusted proposal summary rather than
    # allowing the LLM to modify booking details.

    if pending_action is not None:

        answer = (
            pending_action["summary"]
            + "\n\nThis operation is awaiting confirmation."
            + "\nNo database changes have been made."
        )

    return {
        "agent_results": [
            {
                "agent": "reservation",
                "answer": answer
            }
        ],

        "pending_action": pending_action,

        "llm_calls": (
            state["llm_calls"] + service.llm_calls
        )
    }
