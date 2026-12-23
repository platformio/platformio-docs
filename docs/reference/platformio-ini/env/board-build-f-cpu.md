---
description: "Override the CPU frequency that a board definition gives the build, the F_CPU macro (platformio.ini option board_build.f_cpu)."
---

# `board_build.f_cpu`

- **Type:** String
- **Multiple values:** No
- **Default:** the board's `build.f_cpu`
- **Deprecated name:** `board_f_cpu` (still accepted, with a warning)

The CPU clock frequency of the target device, in hertz, as a C integer
literal with the `L` suffix: `16000000L` is 16 MHz. It replaces the
`build.f_cpu` value of the [board](./board.md) definition. Development
platforms pass it to the compiler, most often as the `F_CPU` macro, and the
framework uses it to compute delays, timers and serial baud rates.

The option doesn't change the clock of the hardware. Set it when the target
device runs at another frequency than the board definition says: a board
with another crystal, or an MCU whose fuses or clock setup select another
clock source. A value that doesn't match the real clock makes `delay()` and
the serial baud rate wrong.

Find the default of a board on its page in [Boards](/hardware/boards), or with
`pio boards --json-output <board_id>`, under `build.f_cpu`.

## Example

An Arduino Uno clone with an 8 MHz crystal:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
board_build.f_cpu = 8000000L
```

The build then compiles with `-DF_CPU=8000000L`, and the `HARDWARE` line of
`pio run` shows `ATMEGA328P 8MHz`.

## See also

- [`board_build.mcu`](./board-build-mcu.md)
- [Create a board definition](../../../core/custom-platforms-and-boards/creating-board.md)
