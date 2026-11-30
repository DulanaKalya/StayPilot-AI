from pathlib import Path
from time import perf_counter
import wave

import httpx

from src.infrastructure.config import settings


OUTPUT_FILE = (
    Path(__file__).resolve().parent
    / "assets"
    / "tts_output.wav"
)


TEXT = (
    "Welcome to Azure Bay Resort. "
    "I am your personal AI hotel concierge. "
    "How may I assist you today?"
)


def main():

    if (
        not settings.deepgram_api_key
        or not settings.deepgram_api_key.get_secret_value()
    ):

        raise RuntimeError(
            "Deepgram API key is missing."
        )

    headers = {

        "Authorization": (
            "Token "
            + settings.deepgram_api_key.get_secret_value()
        ),

        "Content-Type": "application/json"
    }

    params = {

        "model": settings.deepgram_tts_model,

        "encoding": "linear16",

        "container": "wav",

        "sample_rate": settings.deepgram_tts_sample_rate
    }

    payload = {
        "text": TEXT
    }

    print("Generating speech...")

    print(f"\nInput text: {TEXT}")

    start = perf_counter()

    with httpx.Client(timeout=30.0) as client:

        response = client.post(

            "https://api.deepgram.com/v1/speak",

            headers=headers,

            params=params,

            json=payload
        )

        response.raise_for_status()

    elapsed = perf_counter() - start

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    OUTPUT_FILE.write_bytes(
        response.content
    )

    with wave.open(str(OUTPUT_FILE), "rb") as audio:

        sample_rate = audio.getframerate()

        channels = audio.getnchannels()

        bit_depth = audio.getsampwidth() * 8

        duration = (
            audio.getnframes() / sample_rate
        )

    if duration <= 0:

        raise RuntimeError(
            "Generated audio is empty."
        )

    print(f"\nOutput file: {OUTPUT_FILE}")
    print(f"Model: {settings.deepgram_tts_model}")
    print(f"Characters: {len(TEXT)}")
    print(f"Sample rate: {sample_rate} Hz")
    print(f"Channels: {channels}")
    print(f"Bit depth: {bit_depth}")
    print(f"Audio duration: {duration:.2f} seconds")
    print(f"Request latency: {elapsed:.2f} seconds")
    print("\nPASS: Deepgram text-to-speech.")


if __name__ == "__main__":
    main()