import logging

from time import perf_counter
from uuid import UUID

from src.infrastructure.config import settings

from src.database.connection import SessionLocal

from src.services.guest_service import GuestService

from src.services.tool_chat_service import ToolChatService


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    with SessionLocal() as db:

        guest_service = GuestService(db)

        guest = guest_service.get_guest_by_email(
            settings.demo_guest_email
        )

        guest_id = UUID(str(guest["guest_id"]))

    service = ToolChatService(guest_id)

    print("\nStayPilot AI — Unified Assistant")

    print(f"Authenticated guest: {guest['full_name']}")

    print("\nAvailable tools:")

    for tool in service.tools:

        print(f" - {tool.name}")

    print("\nType 'exit' to quit.\n")

    while True:

        message = input("You: ").strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        try:

            start_time = perf_counter()

            response = service.chat(message)

            elapsed = perf_counter() - start_time

            print(f"\nStayPilot AI: {response}")

            print(f"\nResponse time: {elapsed:.2f}s\n")

        except Exception as error:

            print(f"\nError: {type(error).__name__}\n")


if __name__ == "__main__":
    main()
