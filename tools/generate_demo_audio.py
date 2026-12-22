#!/usr/bin/env python3
"""Generate a short, original PCM WAV tone for Sonus X bench testing."""

from pathlib import Path
import math
import struct
import wave

SAMPLE_RATE = 44_100
DURATION_SECONDS = 0.6
AMPLITUDE = 0.15
FADE_SECONDS = 0.03


def generate_demo(output: Path) -> None:
    frame_count = int(SAMPLE_RATE * DURATION_SECONDS)
    fade_frames = int(SAMPLE_RATE * FADE_SECONDS)
    output.parent.mkdir(parents=True, exist_ok=True)
    samples = bytearray()

    for i in range(frame_count):
        t = i / SAMPLE_RATE
        envelope = min(1.0, i / fade_frames, (frame_count - 1 - i) / fade_frames)
        # A soft original two-frequency electronic test signal.
        tone = 0.7 * math.sin(2 * math.pi * 440 * t)
        tone += 0.3 * math.sin(2 * math.pi * 660 * t)
        samples.extend(struct.pack("<h", round(32767 * AMPLITUDE * envelope * tone)))

    with wave.open(str(output), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        wav.writeframes(samples)


def main() -> None:
    repository = Path(__file__).resolve().parents[1]
    output = repository / "examples" / "audio" / "generated" / "sonus-x-demo.wav"
    generate_demo(output)
    print(f"Generated {output}")


if __name__ == "__main__":
    main()
