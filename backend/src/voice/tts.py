from livekit.plugins import deepgram

from src.infrastructure.config import settings


def get_tts() -> deepgram.TTS:

    if (
        not settings.deepgram_api_key
        or not settings.deepgram_api_key.get_secret_value()
    ):

        raise RuntimeError(
            "Deepgram API key is not configured."
        )

    return deepgram.TTS(

        api_key=(
            settings.deepgram_api_key
            .get_secret_value()
        ),

        model=settings.deepgram_tts_model,

        sample_rate=settings.deepgram_tts_sample_rate,

        encoding="linear16"
    )
