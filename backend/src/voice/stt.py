from livekit.plugins import deepgram

from src.infrastructure.config import settings


def get_stt() -> deepgram.STT:

    if (
        not settings.deepgram_api_key
        or not settings.deepgram_api_key.get_secret_value()
    ):
        raise RuntimeError(
            "Deepgram API key is not configured."
        )

    return deepgram.STT(
        api_key=settings.deepgram_api_key.get_secret_value(),
        model=settings.deepgram_stt_model,
        language=settings.deepgram_stt_language,
        interim_results=True,
        smart_format=True,
        keyterm=[
            "StayPilot",
            "Azure Bay Resort",
            "Ocean View",
            "Deluxe",
            "Standard",
            "Family Suite",
            "Presidential Suite",
            "swimming pool",
            "reservation",
            "Sri Lankan breakfast",
            "string hoppers",
            "kiribath",
            "Negombo",
            "Bandaranaike International Airport"
        ]
    )