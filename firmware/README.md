# ESP32 firmware

The current Sonus X firmware exists outside this repository. This directory is reserved for importing it without changing its build system or reorganizing unverified source files.

## Import the existing project

1. Back up the entire working firmware, including the last known successful build and private configuration.
2. Copy the complete buildable project under this directory, preserving relative paths and, for Arduino IDE projects, the sketch folder/name relationship.
3. Include the actual build configuration (`platformio.ini`, Arduino sketch and required source files, or ESP-IDF build files), dependency versions and filesystem layout where applicable.
4. Inspect the sources for hard-coded Wi-Fi/OTA credentials, access tokens, personal paths and bundled copyrighted audio.
5. Replace real credentials with documented placeholders or an ignored local configuration. Confirm the application still builds.
6. Build and bench-test using the same ESP32 core and library versions as the working local prototype before refactoring.
7. Update this document with exact build commands, target board, flash/partition configuration and expected test result.

Example layout to evolve into only after reviewing the source:

```text
firmware/
└── sonus-x/           # actual buildable project root
    ├── [build configuration]
    ├── [source files]
    └── [filesystem data, if used]
```

No dummy sketch, pin initialization or invented build environment is supplied: a placeholder firmware could be mistaken for a safe flashable release.

See [hardware reference](../hardware/README.md) and [development workflow](../docs/development.md).
