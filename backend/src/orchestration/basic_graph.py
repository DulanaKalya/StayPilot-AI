from datetime import datetime
from zoneinfo import ZoneInfo
from uuid import UUID

from langchain_core.messages import (
    SystemMessage,
    AIMessage
)

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from src.services.tool_chat_service import ToolChatService

from src.prompts.tool_agent import TOOL_AGENT_SYSTEM_PROMPT


class BasicAgentState(MessagesState):

    llm_calls: int


def build_basic_graph(guest_id: UUID):

    service = ToolChatService(guest_id)

    # Node 1: Invoke the LLM.

    def agent_node(state: BasicAgentState):

        current_date = datetime.now(
            ZoneInfo("Asia/Colombo")
        ).date()

        system_prompt = TOOL_AGENT_SYSTEM_PROMPT.format(
            current_date=current_date.isoformat()
        )

        response = service.llm_with_tools.invoke([
            SystemMessage(content=system_prompt),
            *state["messages"]
        ])

        return {
            "messages": [response],
            "llm_calls": state.get("llm_calls", 0) + 1
        }

    # Node 2: Execute requested tools.

    def tool_node(state: BasicAgentState):

        last_message = state["messages"][-1]

        tool_messages = []

        for tool_call in last_message.tool_calls:

            result = service.execute_tool(tool_call)

            tool_messages.append(result)

        return {
            "messages": tool_messages
        }

    # Node 3: Handle processing failures.

    def fallback_node(state: BasicAgentState):

        return {
            "messages": [
                AIMessage(
                    content=(
                        "I couldn't complete your request. "
                        "Please try rephrasing it."
                    )
                )
            ]
        }

    # Conditional routing function.

    def route_after_agent(state: BasicAgentState):

        last_message = state["messages"][-1]

        if last_message.invalid_tool_calls:

            return "fallback"

        if not last_message.tool_calls:

            return "finish"

        if state["llm_calls"] >= service.MAX_TOOL_ROUNDS:

            return "fallback"

        return "tools"

    # Build the graph.

    builder = StateGraph(BasicAgentState)

    builder.add_node("agent", agent_node)

    builder.add_node("tools", tool_node)

    builder.add_node("fallback", fallback_node)

    builder.add_edge(START, "agent")

    builder.add_conditional_edges(
        "agent",
        route_after_agent,
        {
            "tools": "tools",
            "fallback": "fallback",
            "finish": END
        }
    )

    builder.add_edge("tools", "agent")

    builder.add_edge("fallback", END)

    return builder.compile()
