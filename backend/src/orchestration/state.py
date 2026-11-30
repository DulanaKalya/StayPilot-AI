import operator

from typing import Annotated, Any, Literal, TypedDict

from langchain_core.messages import HumanMessage

from langgraph.graph import MessagesState


AgentName = Literal[
    "reservation",
    "concierge",
    "guest_services"
]


ActionName = Literal[
    "create_reservation",
    "cancel_reservation",
    "create_service_request",
    "cancel_service_request"
]


class AgentResult(TypedDict):

    agent: AgentName

    answer: str


class PendingAction(TypedDict):

    action_id: str

    action: ActionName

    arguments: dict[str, Any]

    summary: str


class AgentState(MessagesState):

    user_message: str

    intent: dict[str, Any] | None

    active_agent: AgentName | None

    remaining_agents: list[AgentName]

    agent_results: Annotated[
        list[AgentResult],
        operator.add
    ]

    pending_action: PendingAction | None

    final_response: str | None

    llm_calls: int

    errors: Annotated[
        list[str],
        operator.add
    ]

    routing_plan: dict[str, Any] | None

    confirmation_owner: str | None

    confirmation_approved: bool | None

    action_response: str | None

    conversation_owner: str | None

    guest_preferences: dict[str, str]

    memory_notice: str | None

    memory_read_failed: bool

def create_initial_state(
    message: str
) -> AgentState:

    message = message.strip()


    if not message:

        raise ValueError(
            "Message cannot be empty."
        )

    return {
        "messages": [
            HumanMessage(content=message)
        ],

        "user_message": message,

        "intent": None,

        "active_agent": None,

        "remaining_agents": [],

        "agent_results": [],

        "pending_action": None,

        "final_response": None,

        "llm_calls": 0,

        "errors": [],

        "routing_plan": None,

        "confirmation_owner": None,

        "confirmation_approved": None,

        "action_response": None,

        "conversation_owner": None,

        "guest_preferences": {},

        "memory_notice": None,

        "memory_read_failed": False,

    }
