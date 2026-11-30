from langgraph.runtime import Runtime

from src.orchestration.state import (
    AgentState,
    PendingAction
)

from src.orchestration.context import AgentContext

from src.services.tool_chat_service import ToolChatService

from src.tools.guest_service_tools import (
    build_guest_service_tools
)

from src.prompts.guest_services import (
    GUEST_SERVICES_SYSTEM_PROMPT
)

from src.memory.short_term import get_recent_history

from src.tools.memory_tools import (
    build_service_memory_tool
)

from src.memory.procedural import build_agent_prompt

def guest_services_node(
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

    tools = build_guest_service_tools(
        guest_id=guest_id,
        pending_actions=pending_actions
    )

    tools.append(
        build_service_memory_tool(
            guest_id=guest_id
        )
    )

    system_prompt = build_agent_prompt(
        agent="guest_services",
        base_prompt=GUEST_SERVICES_SYSTEM_PROMPT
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
                "agent": "guest_services",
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