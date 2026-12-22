# Configuration

## Audio baseline

The bench-tested format was mono WAV containing 16-bit PCM at 44.1 kHz. Support for other formats has not been verified for the firmware currently intended for import.

Generate a short original test file using the [example utility](../examples/audio/README.md).

## Private settings

Wi-Fi credentials, OTA authentication secrets and personal device configuration must remain local. The repository excludes common private configuration filenames using [the Git ignore rules](../.gitignore). An ignore file does not prevent secrets inside an ordinary tracked source file from being published.

## Planned profile structure

The intended configuration will associate sound files with power-on, eject and shutdown events, with user-adjustable settings such as volume. The precise JSON schema, storage mechanism, API and supported parameters will be documented after reviewing the existing firmware. No untested configuration file is provided as if it were functional.
