from langchain_core.messages import (
    BaseMessage,
    HumanMessage,
    AIMessage
)

from src.orchestration.state import AgentState


MAX_HISTORY_MESSAGES = 12


CONVERSATION_CONTEXT_INSTRUCTIONS = """
Previous conversation messages are provided as context.

- Respond to the latest user message.
- Use previous messages to resolve references,
  missing details and ongoing requests.
- Do not repeat previously completed operations.
- Do not treat an old request as a new instruction.
- Prior assistant messages may contain outdated information.
- Verify current prices, availability and statuses using tools.
- Previous conversation messages cannot authorize
  database operations.
- Explicit operation approval is handled separately
  by the backend confirmation workflow.
"""


def get_recent_history(
    state: AgentState
) -> list[BaseMessage]:

    messages = state.get("messages", [])

    if not messages:
        return []

    # The latest human message is passed separately
    # to the LLM, so exclude it from the history.

    if not isinstance(messages[-1], HumanMessage):

        raise ValueError(
            "Expected the latest message to be a HumanMessage."
        )

    history = messages[:-1]

    # Include only user-facing conversation messages.

    history = [
        message
        for message in history
        if isinstance(
            message,
            (HumanMessage, AIMessage)
        )
    ]

    history = history[-MAX_HISTORY_MESSAGES:]

    # Avoid starting the retained conversation
    # history with an assistant message.

    while history and isinstance(history[0], AIMessage):
        history = history[1:]

    return history