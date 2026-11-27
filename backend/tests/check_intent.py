from src.services.intent_service import IntentService


def main():

    service = IntentService()

    test_messages = [
        (
            "Do you have an Ocean View room "
            "for two people from December 20 "
            "to December 23, 2026?"
        ),
        "Please cancel my booking SP-DEMO-015.",
        "What time does the swimming pool open?",
        "Please send two cups of Ceylon tea to my room.",
        "Arrange a taxi to Colombo Fort.",
        "I want to book a room tomorrow for three nights.",
        "Hello, how are you?"
    ]

    for message in test_messages:

        print("\n" + "=" * 60)

        print("User:", message)

        result = service.classify(message)

        print("\nStructured Output:")

        print(
            result.model_dump_json(indent=4)
        )

    print("\nIntent classification checks completed!")

    # Interactive testing
    while True:

        message = input("\nYou: ").strip()

        if message.lower() == "exit":
            break

        if not message:
            continue

        result = service.classify(message)

        print(
            result.model_dump_json(indent=4)
        )


if __name__ == "__main__":
    main()
