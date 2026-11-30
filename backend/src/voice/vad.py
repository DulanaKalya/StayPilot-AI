from livekit.agents import vad
from livekit.plugins import silero

from src.infrastructure.config import settings


def get_vad() -> vad.VAD:

    return silero.VAD.load(

        activation_threshold=(
            settings.vad_activation_threshold
        ),

        min_speech_duration=(
            settings.vad_min_speech_duration
        ),

        min_silence_duration=(
            settings.vad_min_silence_duration
        ),

        prefix_padding_duration=(
            settings.vad_prefix_padding_duration
        ),

        sample_rate=16000,

        force_cpu=True
    )