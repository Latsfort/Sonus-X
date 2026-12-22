# Installation

## Current availability

Sonus X is a bench-tested prototype. Source firmware, flash artifacts, complete wiring instructions and console integration tests are not yet published. There is no supported end-user installation procedure at this stage.

## Development prerequisites

- ESP32 DevKit V1 and the audio components listed in the [hardware reference](../hardware/README.md).
- A suitable USB data cable and development computer.
- The actual firmware source and its matching toolchain/dependencies.
- An independently verified bench configuration.

## Before a public installation guide can be released

1. Import the original firmware and document its build environment.
2. Validate a clean build and generate flash artifacts with checksums.
3. Confirm complete power and signal wiring for the target board.
4. Verify startup, playback, event handling and recovery on hardware.
5. Publish a board-specific guide with clear limitations.

Do not flash an unknown binary or use the prototype signal mapping as an installation diagram. Use the [release checklist](releases.md) to track readiness.
