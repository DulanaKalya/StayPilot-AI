from uuid import UUID, uuid4

from src.infrastructure.config import settings

from src.voice.token_service import LiveKitTokenService

from src.schemas.voice import VoiceSessionResponse


class VoiceSessionService:

    def __init__(self):

        self.token_service = LiveKitTokenService()

    def create_session(
        self,
        guest_id: UUID
    ) -> VoiceSessionResponse:

        # A fresh room per session keeps guests' audio isolated.
        session_id = uuid4().hex

        room_name = (
            f"staypilot-voice-{session_id}"
        )

        participant_identity = (
            f"guest-{session_id}"
        )

        participant_token = (
            self.token_service.create_voice_token(
                room_name=room_name,
                participant_identity=participant_identity,
                participant_name="Guest",
                guest_id=str(guest_id)
            )
        )

        return VoiceSessionResponse(
            server_url=self.token_service.url,
            participant_token=participant_token,
            room_name=room_name,
            participant_identity=participant_identity,
            expires_in=settings.livekit_token_ttl_minutes * 60
        )
