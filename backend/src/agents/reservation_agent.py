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

from src.memory.short_term import get_recent_history

from src.tools.memory_tools import (
    build_reservation_memory_tool
)

from src.memory.procedural import build_agent_prompt


def reservation_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    guest_id = runtime.context.guest_id

    existing_action = state["pending_action"]

    pending_actions: list[PendingAction] = (
        [existing_action]
        if existing_action is not None
        else []
    )

    tools = build_reservation_tools(
        guest_id=guest_id,
        pending_actions=pending_actions
    )

    tools.append(
        build_reservation_memory_tool(
            guest_id=guest_id
        )
    )

    system_prompt = build_agent_prompt(
        agent="reservation",
        base_prompt=RESERVATION_SYSTEM_PROMPT
    )

    service = ToolChatService(

        guest_id=guest_id,

        tools=tools,

        system_prompt=system_prompt
    )

    answer = service.chat(

        message=state["user_message"],

        history=get_recent_history(state),

        preferences=state.get(
            "guest_preferences",
            {}
        )
    )

    new_action = None

    if existing_action is None and pending_actions:

        new_action = pending_actions[0]

        answer = (
            new_action["summary"]
            + "\n\nThis operation is awaiting confirmation."
            + "\nNo database changes have been made."
        )

    updates = {
        "agent_results": [
            {
                "agent": "reservation",
                "answer": answer
            }
        ],

        "llm_calls": (
            state["llm_calls"] + service.llm_calls
        )
    }

    if new_action is not None:

        updates["pending_action"] = new_action

    return updates
