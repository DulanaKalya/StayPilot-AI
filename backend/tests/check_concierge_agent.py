import logging

from uuid import uuid4
from time import perf_counter

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from src.orchestration.state import (
    AgentState,
    create_initial_state
)

from src.orchestration.context import AgentContext

from src.agents.concierge_agent import concierge_node


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    # Synthetic identity for this isolated test.
    # The Concierge Agent does not access guest records.

    context = AgentContext(
        guest_id=uuid4()
    )

    builder = StateGraph(
        AgentState,
        context_schema=AgentContext
    )

    builder.add_node(
        "concierge",
        concierge_node
    )

    builder.add_edge(START, "concierge")

    builder.add_edge("concierge", END)

    graph = builder.compile()

    print("\nStayPilot AI — Concierge Agent")

    print("Type 'exit' to quit.\n")

    while True:

        message = input("You: ").strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        start_time = perf_counter()

        result = graph.invoke(
            create_initial_state(message),
            context=context
        )

        print("\n--- AGENT RESPONSE ---")

        for agent_result in result["agent_results"]:

            print(agent_result["answer"])

        print(
            "\nPending action:",
            result["pending_action"]
        )

        print(
            "LLM calls:",
            result["llm_calls"]
        )

        print(
            f"Response time: "
            f"{perf_counter() - start_time:.2f}s\n"
        )


if __name__ == "__main__":
    main()