from uuid import uuid4

from langchain_core.messages import HumanMessage

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from src.orchestration.state import AgentState
from src.orchestration.context import AgentContext
from src.orchestration.initialize_turn import initialize_turn_node

from src.memory.short_term import get_recent_history


def mock_agent(state: AgentState):

    return {
        "agent_results": [
            {
                "agent": "concierge",
                "answer": state["user_message"]
            }
        ],
        "llm_calls": 1
    }


def main():

    builder = StateGraph(
        AgentState,
        context_schema=AgentContext
    )

    builder.add_node(
        "initialize_turn",
        initialize_turn_node
    )

    builder.add_node(
        "agent",
        mock_agent
    )

    builder.add_edge(START, "initialize_turn")
    builder.add_edge("initialize_turn", "agent")
    builder.add_edge("agent", END)

    graph = builder.compile(
        checkpointer=InMemorySaver()
    )

    context = AgentContext(
        guest_id=uuid4()
    )

    config = {
        "configurable": {
            "thread_id": str(uuid4())
        }
    }

    for message in [
        "Ocean View room",
        "December 20 to 23",
        "Two guests"
    ]:

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=message)
                ],
                "user_message": message
            },
            config=config,
            context=context
        )

        assert len(result["agent_results"]) == 1

        assert result["llm_calls"] == 1

    assert len(result["messages"]) == 3

    assert len(get_recent_history(result)) == 2

    print("PASS: Conversation messages retained.")

    print("PASS: Previous agent results cleared.")

    print("PASS: LLM call counter reset.")

    print("PASS: Recent history retrieved.")


if __name__ == "__main__":
    main()