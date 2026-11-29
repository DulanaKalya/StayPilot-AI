import logging

from uuid import UUID, uuid4

from langgraph.graph import StateGraph, START, END

from langgraph.checkpoint.memory import InMemorySaver

from src.infrastructure.config import settings

from src.database.connection import SessionLocal

from src.services.guest_service import GuestService

from src.orchestration.state import (
    AgentState,
    create_initial_state
)

from src.orchestration.context import AgentContext

from src.orchestration.confirmation import (
    route_to_confirmation,
    bind_confirmation_node,
    confirmation_node,
    execute_action_node,
    resume_confirmation
)

from src.agents.reservation_agent import (
    reservation_node
)

from src.agents.guest_services_agent import (
    guest_services_node
)


def build_test_graph(agent_node):

    builder = StateGraph(
        AgentState,
        context_schema=AgentContext
    )

    builder.add_node(
        "agent",
        agent_node
    )

    builder.add_node(
        "bind_confirmation",
        bind_confirmation_node
    )

    builder.add_node(
        "confirmation",
        confirmation_node
    )

    builder.add_node(
        "execute_action",
        execute_action_node
    )

    builder.add_edge(
        START,
        "agent"
    )

    builder.add_conditional_edges(
        "agent",
        route_to_confirmation,
        {
            "bind_confirmation": "bind_confirmation",
            "finish": END
        }
    )

    builder.add_edge(
        "bind_confirmation",
        "confirmation"
    )

    builder.add_edge(
        "confirmation",
        "execute_action"
    )

    builder.add_edge(
        "execute_action",
        END
    )

    checkpointer = InMemorySaver()

    return builder.compile(
        checkpointer=checkpointer
    )


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    with SessionLocal() as db:

        guest = GuestService(db).get_guest_by_email(
            settings.demo_guest_email
        )

        guest_id = UUID(
            str(guest["guest_id"])
        )

    context = AgentContext(
        guest_id=guest_id
    )

    print("\nSelect an agent:")

    print("1. Reservation Agent")
    print("2. Guest Services Agent")

    choice = input("Choice: ").strip()

    if choice == "1":

        agent = reservation_node

    elif choice == "2":

        agent = guest_services_node

    else:

        print("Invalid choice.")

        return

    graph = build_test_graph(agent)

    print("\nStayPilot AI — Confirmation Test")

    print("WARNING: Approved operations modify the database.")

    print("Use synthetic demo data only.")

    print("Type 'exit' to quit.\n")

    while True:

        message = input("You: ").strip()

        if message.lower() == "exit":

            break

        if not message:

            continue

        config = {
            "configurable": {
                "thread_id": str(uuid4())
            },
            "recursion_limit": 20
        }

        result = graph.invoke(
            create_initial_state(message),

            config=config,

            context=context
        )

        print("\n--- AGENT RESPONSE ---")

        for item in result["agent_results"]:

            print(item["answer"])

        interrupts = result.get(
            "__interrupt__",
            ()
        )

        if not interrupts:

            print("\nNo confirmation required.\n")

            continue

        payload = interrupts[0].value

        print("\n--- CONFIRMATION REQUIRED ---")

        print(payload["summary"])

        print(
            "\nAction ID:",
            payload["action_id"]
        )

        print(
            "Thread ID:",
            config["configurable"]["thread_id"]
        )

        print("\nGraph is paused.")

        while True:

            decision = input(
                "Confirm operation? (yes/no): "
            ).strip().lower()

            if decision in {"yes", "no"}:

                break

            print("Please enter yes or no.")

        result = resume_confirmation(
            graph=graph,

            config=config,

            context=context,

            action_id=payload["action_id"],

            approved=(decision == "yes")
        )

        print("\n--- OPERATION RESULT ---")

        print(result["action_response"])

        print(
            "\nPending action:",
            result["pending_action"]
        )

        print(
            "LLM calls:",
            result["llm_calls"]
        )

        print()


if __name__ == "__main__":
    main()