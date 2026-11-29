import json
import logging

from uuid import UUID, uuid4

from time import perf_counter

from src.infrastructure.config import settings

from src.database.connection import SessionLocal

from src.services.guest_service import GuestService

from src.orchestration.state import (
    create_initial_state
)

from src.orchestration.context import AgentContext

from src.orchestration.multi_agent_graph import (
    build_multi_agent_graph
)

from src.orchestration.confirmation import (
    resume_confirmation
)


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    # Get the authenticated demo guest.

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

    # Compile once and reuse the graph.

    graph = build_multi_agent_graph()

    print("\nStayPilot AI — Multi-Agent Assistant")

    print(
        f"Authenticated guest: {guest['full_name']}"
    )

    print("Type 'exit' to quit.")

    print(
        "Approved operations modify the demo database.\n"
    )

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
            "recursion_limit": 30
        }

        start_time = perf_counter()

        try:

            result = graph.invoke(
                create_initial_state(message),

                config=config,

                context=context
            )

            elapsed = perf_counter() - start_time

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

            print("\n--- ASSISTANT RESPONSE ---")

            print(result["final_response"])

            print(
                "\nLLM calls:",
                result["llm_calls"]
            )

            print(
                f"Response time: {elapsed:.2f}s"
            )

            interrupts = result.get(
                "__interrupt__",
                ()
            )

            if not interrupts:

                print()

                continue

            # Human confirmation is required.

            payload = interrupts[0].value

            print("\n--- CONFIRMATION REQUIRED ---")

            print(payload["summary"])

            print(
                "\nAction ID:",
                payload["action_id"]
            )

            while True:

                decision = input(
                    "Confirm operation? (yes/no): "
                ).strip().lower()

                if decision in {"yes", "no"}:

                    break

                print(
                    "Please enter yes or no."
                )

            resume_start = perf_counter()

            result = resume_confirmation(
                graph=graph,

                config=config,

                context=context,

                action_id=payload["action_id"],

                approved=(decision == "yes")
            )

            print("\n--- OPERATION RESULT ---")

            print(result["final_response"])

            print(
                "\nPending action:",
                result["pending_action"]
            )

            print(
                "Total LLM calls:",
                result["llm_calls"]
            )

            print(
                f"Confirmation processing time: "
                f"{perf_counter() - resume_start:.2f}s\n"
            )

        except Exception:

            logging.exception(
                "Multi-agent execution failed."
            )

            print(
                "\nUnable to complete the request. "
                "If you approved an operation, check its "
                "current status before retrying.\n"
            )


if __name__ == "__main__":
    main()