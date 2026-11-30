from langgraph.types import Overwrite
from langgraph.runtime import Runtime

from src.orchestration.state import AgentState
from src.orchestration.context import AgentContext


def initialize_turn_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    guest_id = str(runtime.context.guest_id)

    existing_owner = state.get("conversation_owner")

    if (
        existing_owner is not None
        and existing_owner != guest_id
    ):

        raise PermissionError(
            "Unauthorized conversation."
        )

    if state.get("pending_action") is not None:

        raise ValueError(
            "Resolve the pending operation first."
        )

    return {
        "conversation_owner": guest_id,

        "intent": None,

        "routing_plan": None,

        "active_agent": None,

        "remaining_agents": [],

        "agent_results": Overwrite([]),

        "pending_action": None,

        "confirmation_owner": None,

        "confirmation_approved": None,

        "action_response": None,

        "final_response": None,

        "llm_calls": 0,

        "errors": Overwrite([])
    }