import json
import logging

from uuid import uuid4
from time import perf_counter

from langgraph.graph import StateGraph, START, END

from src.orchestration.state import (
    AgentState,
    AgentName,
    create_initial_state
)

from src.orchestration.context import AgentContext

from src.agents.supervisor import (
    supervisor_node,
    route_after_supervisor
)

from src.orchestration.finalizer import finalize_node


def build_mock_agent(agent_name: AgentName):

    def mock_node(state: AgentState):

        print(
            f"\nExecuting agent: {agent_name}"
        )

        return {
            "agent_results": [
                {
                    "agent": agent_name,
                    "answer": (
                        f"[Mock] {agent_name} agent executed."
                    )
                }
            ]
        }

    return mock_node


def build_test_graph():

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
        build_mock_agent("reservation")
    )

    builder.add_node(
        "concierge",
        build_mock_agent("concierge")
    )

    builder.add_node(
        "guest_services",
        build_mock_agent("guest_services")
    )

    builder.add_node(
        "finalize",
        finalize_node
    )

    builder.add_edge(
        START,
        "supervisor"
    )

    builder.add_conditional_edges(
        "supervisor",
        route_after_supervisor,
        {
            "reservation": "reservation",
            "concierge": "concierge",
            "guest_services": "guest_services",
            "finalize": "finalize"
        }
    )

    builder.add_edge(
        "reservation",
        "supervisor"
    )

    builder.add_edge(
        "concierge",
        "supervisor"
    )

    builder.add_edge(
        "guest_services",
        "supervisor"
    )

    builder.add_edge(
        "finalize",
        END
    )

    return builder.compile()


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    graph = build_test_graph()

    context = AgentContext(
        guest_id=uuid4()
    )

    print("\nStayPilot AI — Supervisor Test")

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
            context=context,
            config={
                "recursion_limit": 20
            }
        )

        print("\n--- ROUTING PLAN ---")

        print(
            json.dumps(
                result["routing_plan"],
                indent=4
            )
        )

        print("\n--- EXECUTED AGENTS ---")

        for item in result["agent_results"]:

            print(item["agent"])

        print("\n--- FINAL RESPONSE ---")

        print(result["final_response"])

        print(
            "\nLLM calls:",
            result["llm_calls"]
        )

        print(
            "Remaining agents:",
            result["remaining_agents"]
        )

        print(
            f"Response time: "
            f"{perf_counter() - start_time:.2f}s\n"
        )


if __name__ == "__main__":
    main()
