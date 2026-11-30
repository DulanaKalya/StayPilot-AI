from pydantic import BaseModel


class VoiceSessionResponse(BaseModel):

    server_url: str

    participant_token: str

    room_name: str

    participant_identity: str

    expires_in: int
