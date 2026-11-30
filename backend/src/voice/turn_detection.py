from livekit.agents import (
    TurnHandlingOptions,
    inference
)

from src.infrastructure.config import settings


def get_turn_handling() -> TurnHandlingOptions:

    return TurnHandlingOptions(

        turn_detection=inference.TurnDetector(
            version="v1-mini"
        ),

        endpointing={
            "mode": "fixed",
            "min_delay": 0.8,
            "max_delay": 3.0
        },

        interruption={
            "enabled": True,
            "mode": "vad",
            "min_duration": 0.5,
            "min_words": 1,
            "resume_false_interruption": True
        },

        preemptive_generation={
            "enabled": False
        }
    )