# Original example audio

The repository deliberately excludes commercial game, anime and console audio.

Generate an original short test tone locally from the repository root:

```sh
python3 tools/generate_demo_audio.py
```

On Windows, `py -3 tools/generate_demo_audio.py` works if the Python launcher is installed.

Output: `examples/audio/generated/sonus-x-demo.wav`.

The sample is mono 44.1 kHz, 16-bit PCM WAV. It is generated from pure sine waves with a short fade-in and fade-out, uses no third-party recordings, and is suitable as a format test for the imported firmware. Start playback at a low volume.

The generated file is ignored by Git. User-created sound packs should be licensed and distributed separately when appropriate.
