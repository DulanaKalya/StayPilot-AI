from datetime import timedelta
import json

from livekit import api

from src.infrastructure.config import settings


class LiveKitTokenService:

    def __init__(self):

        if (
            not settings.livekit_url
            or not settings.livekit_api_key
            or not settings.livekit_api_secret
            or not settings.livekit_api_secret.get_secret_value()
        ):

            raise RuntimeError(
                "LiveKit credentials are not configured."
            )

        self.url = settings.livekit_url

        self.api_key = settings.livekit_api_key

        self.api_secret = (
            settings.livekit_api_secret
            .get_secret_value()
        )

    def create_token(
        self,
        room_name: str,
        participant_identity: str,
        participant_name: str
    ) -> str:

        grants = api.VideoGrants(

            room_join=True,

            room=room_name,

            can_publish=True,

            can_subscribe=True,

            can_publish_data=True,

            can_publish_sources=["microphone"]
        )

        token = (
            api.AccessToken(
                api_key=self.api_key,
                api_secret=self.api_secret
            )
            .with_identity(
                participant_identity
            )
            .with_name(
                participant_name
            )
            .with_grants(
                grants
            )
            .with_ttl(
                timedelta(minutes=15)
            )
            .to_jwt()
        )

        return token

    def create_voice_token(
        self,
        room_name: str,
        participant_identity: str,
        participant_name: str,
        guest_id: str
    ) -> str:

        grants = api.VideoGrants(
            room_join=True,
            room=room_name,
            can_publish=True,
            can_subscribe=True,
            can_publish_data=False,
            can_publish_sources=[
                "microphone"
            ],
            can_update_own_metadata=False
        )

        metadata = json.dumps({
            "guest_id": guest_id,
            "participant_identity": participant_identity,
            "application": "staypilot-ai",
            "channel": "web"
        })

        # Token-based explicit dispatch: LiveKit creates the
        # room on first join and dispatches the named agent.
        room_config = api.RoomConfiguration(
            empty_timeout=settings.livekit_room_empty_timeout,
            departure_timeout=(
                settings.livekit_room_departure_timeout
            ),
            agents=[
                api.RoomAgentDispatch(
                    agent_name=settings.livekit_agent_name,
                    metadata=metadata
                )
            ]
        )

        token = (
            api.AccessToken(
                api_key=self.api_key,
                api_secret=self.api_secret
            )
            .with_identity(
                participant_identity
            )
            .with_name(
                participant_name
            )
            .with_grants(
                grants
            )
            .with_room_config(
                room_config
            )
            .with_ttl(
                timedelta(
                    minutes=settings.livekit_token_ttl_minutes
                )
            )
            .to_jwt()
        )

        return token
