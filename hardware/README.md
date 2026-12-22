# Hardware reference

## Prototype bill of materials

| Item | Prototype reference |
| --- | --- |
| MCU development board | ESP32 DevKit V1, ESP32-D0WD-V3, 4 MB flash |
| Digital-to-analog converter | Freenove ES7148 I2S module |
| Audio power amplifier | PAM8403 module |
| Speaker | 4 Ω / 3 W |
| Console under investigation | Xbox 360 Falcon motherboard |

## Bench-tested I2S signal mapping

| ESP32 GPIO | ES7148 signal |
| --- | --- |
| GPIO 3 | MCLK |
| GPIO 26 | BCK / BCLK |
| GPIO 25 | LRCLK |
| GPIO 22 | DATA |

This table records the prototype's digital audio signal mapping only. Supply, grounding, analog wiring and protection are deliberately not inferred from it. GPIO 3 also serves a serial function on typical ESP32 hardware; confirm the implications for the actual firmware and board.

## Console investigation

The earlier Falcon investigation recorded a 5 V standby supply and an eject signal measured around 3.3 V. The power-event detection method was not resolved at that stage. These are historical observations, **not approved tap points or a complete connection guide**.

Before integration:

- Identify and verify the exact board revision and electrical interface.
- Establish voltage levels, current budget and appropriate input conditioning/protection.
- Document and validate power behavior and event detection on a bench setup.
- Work only on fully disconnected equipment when making physical modifications. Do not work on the console power supply.

See [schematics status](schematics/README.md). A complete installation procedure remains pending verification.
