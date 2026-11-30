import asyncio
import wave

from pathlib import Path

from livekit import rtc
from livekit.agents import vad

from src.voice.vad import get_vad


AUDIO_FILE = (
    Path(__file__).resolve().parent
    / "assets"
    / "sample.wav"
)


async def main():

    if not AUDIO_FILE.exists():
        raise FileNotFoundError(AUDIO_FILE)

    detector = get_vad()

    print("Silero VAD model loaded.")

    with wave.open(str(AUDIO_FILE), "rb") as audio:

        sample_rate = audio.getframerate()

        channels = audio.getnchannels()

        sample_width = audio.getsampwidth()

        if (
            sample_rate != 16000
            or channels != 1
            or sample_width != 2
        ):
            raise ValueError(
                "Expected 16 kHz, 16-bit mono WAV."
            )

        pcm = audio.readframes(
            audio.getnframes()
        )

    # Append silence so the detector can observe
    # the end of the last speech segment.
    pcm += bytes(sample_rate * sample_width)

    frame_duration_ms = 20

    samples_per_frame = (
        sample_rate * frame_duration_ms // 1000
    )

    bytes_per_frame = (
        samples_per_frame * sample_width
    )

    stream = detector.stream()

    start_count = 0
    end_count = 0
    max_probability = 0.0

    try:

        for offset in range(
            0, len(pcm), bytes_per_frame
        ):

            chunk = pcm[
                offset:offset + bytes_per_frame
            ]

            # Pad the final incomplete frame.
            chunk = chunk.ljust(
                bytes_per_frame, b"\x00"
            )

            frame = rtc.AudioFrame(

                data=chunk,

                sample_rate=sample_rate,

                num_channels=channels,

                samples_per_channel=samples_per_frame
            )

            stream.push_frame(frame)

        stream.end_input()

        async with asyncio.timeout(30):

            async for event in stream:

                if event.type == (
                    vad.VADEventType.START_OF_SPEECH
                ):

                    start_count += 1

                    print(
                        f"Speech started: "
                        f"{event.timestamp:.2f}s"
                    )

                elif event.type == (
                    vad.VADEventType.INFERENCE_DONE
                ):

                    max_probability = max(
                        max_probability,
                        event.probability
                    )

                elif event.type == (
                    vad.VADEventType.END_OF_SPEECH
                ):

                    end_count += 1

                    print(
                        f"Speech ended: "
                        f"{event.timestamp:.2f}s"
                    )

    finally:

        await stream.aclose()

    print(f"\nSpeech starts: {start_count}")

    print(f"Speech ends: {end_count}")

    print(
        f"Maximum speech probability: "
        f"{max_probability:.3f}"
    )

    assert start_count > 0, "No speech detected."

    assert end_count > 0, "No speech ending detected."

    print("\nPASS: Silero VAD.")


if __name__ == "__main__":

    asyncio.run(main())