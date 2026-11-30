import asyncio

import httpx

from livekit import rtc

from src.schemas.voice import VoiceSessionResponse


FRONTEND_URL = "http://127.0.0.1:5173"

AGENT_JOIN_TIMEOUT = 30


async def main():

    print("Testing voice session endpoint...")

    async with httpx.AsyncClient(
        timeout=30
    ) as client:

        # Goes through the Vite proxy, which adds the API key.
        response = await client.post(
            f"{FRONTEND_URL}/api/v1/voice/session",
            headers={
                "X-StayPilot-Client": "web"
            }
        )

        response.raise_for_status()

        session = (
            VoiceSessionResponse.model_validate(
                response.json()
            )
        )

    print("\nVoice session credentials received.\n")

    print(f"Room: {session.room_name}")
    print(f"Participant: {session.participant_identity}")
    print(f"Token validity: {session.expires_in} seconds")

    room = rtc.Room()

    agent_joined = asyncio.Event()

    agent_identity: dict[str, str] = {}

    def check_participant(
        participant: rtc.RemoteParticipant
    ):

        agent_identity["value"] = participant.identity

        agent_joined.set()

    @room.on("participant_connected")
    def on_participant_connected(
        participant: rtc.RemoteParticipant
    ):
        check_participant(participant)

    print("\nConnecting to LiveKit...")

    await room.connect(
        session.server_url,
        session.participant_token
    )

    try:

        print("Connected successfully.")

        # The agent may already be in the room before our handler ran.
        for participant in room.remote_participants.values():
            check_participant(participant)

        print("\nWaiting for agent to join...")

        try:

            await asyncio.wait_for(
                agent_joined.wait(),
                timeout=AGENT_JOIN_TIMEOUT
            )

        except asyncio.TimeoutError:

            raise SystemExit(
                f"\nNo agent joined within {AGENT_JOIN_TIMEOUT}s. "
                "Is the worker running in dev mode, and does "
                "LIVEKIT_AGENT_NAME match?"
            )

        print(
            "\nRemote participant joined: "
            f"{agent_identity['value']}"
        )

        print("\nVoice session connection test passed.")

    finally:

        await room.disconnect()

        print("\nDisconnected from LiveKit.")


if __name__ == "__main__":

    asyncio.run(main())
