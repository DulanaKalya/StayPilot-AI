from datetime import timedelta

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