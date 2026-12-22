# Architecture

Sonus X is designed as a separate audio subsystem. The Xbox 360 remains responsible for its normal operation; the ESP32 handles local playback and, eventually, reacts to safely conditioned event signals from the console.

```mermaid
flowchart TD
    C["Console events"] -.-> D["Event detection"]
    D -.-> P["Playback controller"]
    U["Local management UI"] -.-> R["Configuration and profiles"]
    R -.-> P
    F["Audio files"] --> P
    P --> I["I2S output"]
    I --> DAC["ES7148"]
    DAC --> AMP["PAM8403 / speaker"]
```

Solid arrows describe the tested audio path in broad terms; dashed arrows indicate targets requiring firmware import or integration verification.

## Intended module boundaries

| Area | Responsibility |
| --- | --- |
| Event detection | Debounce and translate validated console signals into logical events |
| Audio engine | Read and validate WAV data; stream PCM samples over I2S |
| Playback controller | Select clips and define interruption/queue behavior |
| Profile store | Persist versioned sound assignments and settings |
| Web interface | Local configuration, validation and status |
| Update service | Controlled firmware update and recovery |
| Hardware abstraction | Centralize verified board-specific pins and settings |

These names describe a target design, not existing classes or an already implemented API. The actual firmware must be inspected before adopting them.

## Design constraints

- Audio playback must not interfere with ordinary console operation.
- Keep detected events separate from electrical pin details.
- Fail safely if a sound file or configuration is invalid.
- Do not embed private credentials or unlicensed audio in distributable builds.
