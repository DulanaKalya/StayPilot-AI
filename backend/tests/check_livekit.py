import asyncio

from uuid import uuid4

from livekit import rtc

from src.voice.token_service import (
    LiveKitTokenService
)


async def main():

    token_service = LiveKitTokenService()

    room_name = (
        f"staypilot-test-{uuid4().hex[:8]}"
    )

    guest_token = token_service.create_token(
        room_name=room_name,
        participant_identity="test-guest",
        participant_name="Test Guest"
    )

    agent_token = token_service.create_token(
        room_name=room_name,
        participant_identity="test-agent",
        participant_name="Test Agent"
    )

    guest_room = rtc.Room()

    agent_room = rtc.Room()

    received = asyncio.Event()

    @agent_room.on("data_received")
    def on_data_received(
        packet: rtc.DataPacket
    ):

        message = packet.data.decode("utf-8")

        print(
            f"Agent received: {message}"
        )

        if message == "Hello StayPilot":

            received.set()

    try:

        async with asyncio.timeout(30):

            await agent_room.connect(
                token_service.url,
                agent_token
            )

            print(
                "PASS: Agent connected."
            )

            await guest_room.connect(
                token_service.url,
                guest_token
            )

            print(
                "PASS: Guest connected."
            )

            print(
                f"Room name: {room_name}"
            )

            while (
                "test-agent"
                not in guest_room.remote_participants
            ):

                await asyncio.sleep(0.1)

            print(
                "PASS: Remote participant discovered."
            )

            await guest_room.local_participant.publish_data(

                "Hello StayPilot",

                reliable=True,

                destination_identities=[
                    "test-agent"
                ]
            )

            print(
                "PASS: Data message published."
            )

            await asyncio.wait_for(
                received.wait(),
                timeout=10
            )

            print(
                "PASS: LiveKit data communication."
            )

    finally:

        await asyncio.gather(
            guest_room.disconnect(),
            agent_room.disconnect()
        )

        print(
            "Participants disconnected."
        )

    print(
        "\nAll LiveKit checks passed."
    )


if __name__ == "__main__":

    asyncio.run(main())