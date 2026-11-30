from pathlib import Path
from time import perf_counter

import httpx

from src.infrastructure.config import settings


AUDIO_FILE = (
    Path(__file__).resolve().parent
    / "assets"
    / "sample.wav"
)


def main():

    if (
        not settings.deepgram_api_key
        or not settings.deepgram_api_key.get_secret_value()
    ):

        raise RuntimeError(
            "Deepgram API key is missing."
        )

    if not AUDIO_FILE.exists():

        raise FileNotFoundError(
            f"Audio file not found: {AUDIO_FILE}"
        )

    headers = {

        "Authorization": (
            "Token "
            + settings.deepgram_api_key.get_secret_value()
        ),

        "Content-Type": "audio/wav"
    }

    params = {

        "model": settings.deepgram_stt_model,

        "language": settings.deepgram_stt_language,

        "smart_format": "true"
    }

    audio_data = AUDIO_FILE.read_bytes()

    print("Sending audio to Deepgram...")

    start = perf_counter()

    with httpx.Client(timeout=30.0) as client:

        response = client.post(

            "https://api.deepgram.com/v1/listen",

            headers=headers,

            params=params,

            content=audio_data
        )

        response.raise_for_status()

    elapsed = perf_counter() - start

    result = response.json()

    alternative = (
        result["results"]
        ["channels"][0]
        ["alternatives"][0]
    )

    transcript = alternative["transcript"]

    confidence = alternative["confidence"]

    duration = result["metadata"]["duration"]

    if not transcript.strip():

        raise RuntimeError(
            "No speech was recognized."
        )

    print("\nTranscription:")
    print(transcript)

    print(f"\nConfidence: {confidence:.2%}")

    print(f"Audio duration: {duration:.2f} seconds")

    print(f"Request latency: {elapsed:.2f} seconds")

    print("\nPASS: Deepgram speech-to-text.")


if __name__ == "__main__":
    main()