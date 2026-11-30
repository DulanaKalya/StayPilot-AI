import asyncio

from src.voice.backend_client import (
    VoiceBackendClient
)

from src.voice.session_state import (
    VoiceSessionState
)


async def main():

    client = VoiceBackendClient()

    state = VoiceSessionState()

    first = await client.chat(
        message="What are your room categories?"
    )

    state.update(first)

    print("First response:")
    print(first.response)

    print(f"\nThread ID: {state.thread_id}")

    assert first.status == "completed"
    assert state.thread_id is not None

    original_thread_id = state.thread_id

    second = await client.chat(

        message="How much does the Deluxe one cost?",

        thread_id=state.thread_id
    )

    state.update(second)

    print("\nSecond response:")
    print(second.response)

    assert second.status == "completed"

    assert (
        state.thread_id == original_thread_id
    )

    print("\nPASS: Backend connectivity.")

    print("PASS: Conversation thread reuse.")


if __name__ == "__main__":
    asyncio.run(main())