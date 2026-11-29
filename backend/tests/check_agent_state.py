from uuid import UUID

from langchain_core.messages import AIMessage

from langgraph.graph import StateGraph, START, END

from langgraph.runtime import Runtime

from src.orchestration.state import (
    AgentState,
    create_initial_state
)

from src.orchestration.context import AgentContext


DEMO_GUEST_ID = UUID(
    "550e8400-e29b-41d4-a716-446655440000"
)


def supervisor_node(state: AgentState):

    return {
        "active_agent": "reservation",
        "remaining_agents": ["concierge"]
    }


def reservation_node(
    state: AgentState,
    runtime: Runtime[AgentContext]
):

    guest_id = runtime.context.guest_id

    assert guest_id == DEMO_GUEST_ID

    return {
        "agent_results": [
            {
                "agent": "reservation",
                "answer": "Deluxe rooms cost $100 per night."
            }
        ],
        "active_agent": "concierge",
        "remaining_agents": []
    }


def concierge_node(state: AgentState):

    return {
        "agent_results": [
            {
                "agent": "concierge",
                "answer": "The pool closes at 8 PM."
            }
        ],
        "active_agent": None
    }


def finalize_node(state: AgentState):

    answers = [
        result["answer"]
        for result in state["agent_results"]
    ]

    final_answer = " ".join(answers)

    return {
        "final_response": final_answer,

        "messages": [
            AIMessage(content=final_answer)
        ]
    }


def main():

    builder = StateGraph(
        AgentState,
        context_schema=AgentContext
    )

    builder.add_node(
        "supervisor",
        supervisor_node
    )

    builder.add_node(
        "reservation",
        reservation_node
    )

    builder.add_node(
        "concierge",
        concierge_node
    )

    builder.add_node(
        "finalize",
        finalize_node
    )

    builder.add_edge(START, "supervisor")

    builder.add_edge(
        "supervisor",
        "reservation"
    )

    builder.add_edge(
        "reservation",
        "concierge"
    )

    builder.add_edge(
        "concierge",
        "finalize"
    )

    builder.add_edge("finalize", END)

    graph = builder.compile()

    initial_state = create_initial_state(
        "What is the price of a Deluxe room "
        "and when does the pool close?"
    )

    result = graph.invoke(
        initial_state,

        context=AgentContext(
            guest_id=DEMO_GUEST_ID
        )
    )

    print("\n--- AGENT RESULTS ---")

    for item in result["agent_results"]:

        print(item["agent"], ":", item["answer"])

    print("\n--- FINAL RESPONSE ---")

    print(result["final_response"])

    print("\nMessage count:", len(result["messages"]))

    print("LLM calls:", result["llm_calls"])

    print("Remaining agents:", result["remaining_agents"])

    # Verify reducer preserved both results.

    assert len(result["agent_results"]) == 2

    # Verify message reducer preserved user message.

    assert len(result["messages"]) == 2

    assert result["active_agent"] is None

    assert result["remaining_agents"] == []

    assert result["pending_action"] is None

    assert result["llm_calls"] == 0

    print("\nAll shared state checks passed!")


if __name__ == "__main__":
    main()
