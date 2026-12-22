<p align="center">
  <img src="assets/sonus-x-banner.svg" alt="Sonus X — Custom console audio" width="900">
</p>

# Sonus X

An independent ESP32-based audio controller designed to add customizable sound effects to the Xbox 360.

Sonus X brings embedded audio playback, console event detection and user-configurable sounds together in a dedicated hardware module. The first prototype targets the Xbox 360 Falcon.

**Status: hardware prototype / repository bootstrap.** Audio playback has been demonstrated on the bench; the current local firmware is not yet included in this repository. Do not treat this repository as a ready-to-install release.

## Project goals

- Play short custom sounds independently of the console's native audio.
- React to console power and eject events.
- Provide local management of sound files and profiles.
- Support maintainable firmware updates and documented hardware integration.

## Development status

| Function | Status |
| --- | --- |
| ESP32 + ES7148 I2S audio | Bench-tested |
| WAV playback (mono, 44.1 kHz, 16-bit PCM) | Bench-tested |
| PAM8403 amplifier and speaker | Prototype tested |
| Xbox 360 Falcon standby and eject signal investigation | Preliminary measurements |
| Reliable power/eject/shutdown detection | Integration to verify |
| Local web configuration, audio profiles and OTA | Firmware to import and validate |
| Public firmware builds and installation guide | Pending firmware import |

These are prototype milestones, not compatibility guarantees. See the [roadmap](docs/roadmap.md) for what remains.

## Hardware reference

| Component | Prototype |
| --- | --- |
| Microcontroller | ESP32 DevKit V1 (ESP32-D0WD-V3, 4 MB) |
| Audio DAC | Freenove ES7148 |
| Amplifier | PAM8403 |
| Speaker | 4 Ω / 3 W |
| Target console | Xbox 360 Falcon |

```mermaid
flowchart LR
    X["Xbox 360<br/>Event sensing (planned / to verify)"] -.-> E["ESP32<br/>Sonus X"]
    W["Local web UI<br/>Planned / to verify"] -.-> E
    E -->|I2S| D["ES7148 DAC"]
    D -->|Analog audio| A["PAM8403"]
    A --> S["Speaker"]
```

This diagram describes the intended architecture, not a complete electrical schematic.

## Documentation

| Guide | Purpose |
| --- | --- |
| [Architecture](docs/architecture.md) | System boundaries and intended firmware modules |
| [Hardware and wiring](hardware/README.md) | Prototype components and verified bench connections |
| [Installation](docs/installation.md) | Prerequisites and release readiness |
| [Configuration](docs/configuration.md) | Audio format, configuration and secrets |
| [Firmware](firmware/README.md) | Source location and import checklist |
| [Development](docs/development.md) | Local contribution and testing workflow |
| [Release process](docs/releases.md) | Versioning and publication |
| [Roadmap](docs/roadmap.md) | Engineering milestones |

## Repository layout

```text
Sonus-X/
├── firmware/    # ESP32 source (import pending)
├── hardware/    # Hardware reference and future schematics
├── docs/        # User and developer documentation
├── assets/      # Original project identity and future photos
├── examples/    # Example audio documentation
├── tools/       # Reusable development utilities
└── .github/     # Issue and pull request templates
```

## Getting started

```sh
git clone https://github.com/Latsfort/Sonus-X.git
cd Sonus-X
```

To import an existing source tree, follow [firmware/README.md](firmware/README.md). To generate original test audio without third-party sound assets, see [examples/audio/README.md](examples/audio/README.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).

## License and disclaimer

Created by Nathan ([Latsfort](https://github.com/Latsfort)). Original repository code is available under the [MIT License](LICENSE), subject to third-party license notices.

Sonus X is an unofficial independent project, not affiliated with or endorsed by Microsoft. Xbox and Xbox 360 are trademarks of their respective owners. Hardware changes carry risks; no published document in this initial repository is a complete console installation procedure.
