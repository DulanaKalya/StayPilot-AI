from livekit.agents import TurnHandlingOptions

from src.infrastructure.config import settings


def get_turn_handling() -> TurnHandlingOptions:

    return TurnHandlingOptions(

        turn_detection="vad",

        endpointing={

            "mode": "fixed",

            "min_delay": (
                settings.voice_min_endpointing_delay
            ),

            "max_delay": (
                settings.voice_max_endpointing_delay
            )
        },

        interruption={

            "enabled": True,

            "mode": "vad",

            "min_duration": (
                settings.voice_min_interruption_duration
            ),

            "min_words": 1,

            "resume_false_interruption": True
        },

        preemptive_generation={

            "enabled": False
        }
    )