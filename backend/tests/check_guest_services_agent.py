import json
import logging

from uuid import UUID
from time import perf_counter

from langgraph.graph import StateGraph, START, END

from src.infrastructure.config import settings

from src.database.connection import SessionLocal

from src.services.guest_service import GuestService

from src.orchestration.state import (
    AgentState,
    create_initial_state
)

from src.orchestration.context import AgentContext

from src.agents.guest_services_agent import (
    guest_services_node
)


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    with SessionLocal() as db:

        service = GuestService(db)

        guest = service.get_guest_by_email(
            settings.demo_guest_email
        )

        guest_id = UUID(str(guest["guest_id"]))

    builder = StateGraph(
        AgentState,
        context_schema=AgentContext
    )

    builder.add_node(
        "guest_services",
        guest_services_node
    )

    builder.add_edge(START, "guest_services")

    builder.add_edge("guest_services", END)

    graph = builder.compile()

    print("\nStayPilot AI — Guest Services Agent")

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

            context=AgentContext(
                guest_id=guest_id
            )
        )

        print("\n--- AGENT RESPONSE ---")

        for agent_result in result["agent_results"]:

            print(agent_result["answer"])

        print("\n--- PENDING ACTION ---")

        print(
            json.dumps(
                result["pending_action"],
                indent=4
            )
        )

        print("\nLLM calls:", result["llm_calls"])

        print(
            f"Response time: "
            f"{perf_counter() - start_time:.2f}s\n"
        )


if __name__ == "__main__":
    main()