# Development

## Clone and work locally

```sh
git clone https://github.com/Latsfort/Sonus-X.git
cd Sonus-X
git switch -c feat/your-change
```

The [firmware import guide](../firmware/README.md) explains how to preserve the existing project before reorganizing it. The compiler, board definition, partition layout and dependencies are intentionally not guessed.

## Before every firmware change

- Capture the working baseline and record exact toolchain versions.
- Build the baseline without changes.
- Make one focused change at a time; update documentation if behavior changes.
- Record whether testing was performed on the host, on the bench or on the console.

## Suggested validation matrix for the imported firmware

| Scenario | Expected check |
| --- | --- |
| Boot without a sound file | No crash; clear error or safe fallback |
| Valid mono WAV | Audible playback without distortion |
| Invalid/truncated WAV | Rejected safely |
| Repeated input events | No unexpected looping or lockup |
| Reboot with saved settings | Expected configuration persists, if supported |
| Update interruption | Recovery behavior documented, if OTA is supported |

This matrix defines future tests, not passing results. Never infer full console compatibility from a successful compile.

## Repository utilities

Run `python3 tools/generate_demo_audio.py` from the repository root to create the original WAV sample. No external Python package is required.

## Automated repository checks

Run `python3 -m unittest discover -s tools -p 'test_*.py' -v` from the repository root. These tests cover the generated WAV format, the original banner's XML and relative documentation links. They do not compile ESP32 firmware or verify console integration.
