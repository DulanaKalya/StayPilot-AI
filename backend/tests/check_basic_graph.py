import logging

from uuid import UUID
from time import perf_counter

from langchain_core.messages import HumanMessage

from src.infrastructure.config import settings

from src.database.connection import SessionLocal

from src.services.guest_service import GuestService

from src.orchestration.basic_graph import build_basic_graph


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

    graph = build_basic_graph(guest_id)

    print(
        graph.get_graph().draw_mermaid()
    )

    print("\nStayPilot AI — LangGraph Assistant")

    print("Type 'exit' to quit.\n")

    while True:

        message = input("You: ").strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        start_time = perf_counter()

        result = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=message)
                ],
                "llm_calls": 0
            },
            config={
                "recursion_limit": 20
            }
        )

        answer = result["messages"][-1]

        print(f"\nStayPilot AI: {answer.content}")

        print("LLM calls:", result["llm_calls"])

        print(
            f"Response time: "
            f"{perf_counter() - start_time:.2f}s\n"
        )


if __name__ == "__main__":
    main()
