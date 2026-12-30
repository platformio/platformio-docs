---
description: "Override the microcontroller that a board definition gives the compiler and the upload tool (platformio.ini option board_build.mcu)."
---

# `board_build.mcu`

- **Type:** String
- **Multiple values:** No
- **Default:** the board's `build.mcu`
- **Deprecated name:** `board_mcu` (still accepted, with a warning)

The microcontroller (MCU) of the target device. It replaces the `build.mcu`
value of the [board](./board.md) definition. Development platforms use it to
select the code generation and the device headers of the compiler, such as
`-mmcu=atmega328p` for [Atmel AVR](/hardware/platforms/atmelavr), and some
pass it to the upload tool and the size report too.

Set it when your board carries a variant of the MCU that the board definition
doesn't name, such as a clone of a board with a pin-compatible chip. The value
must be a name that the toolchain of the platform knows: for AVR, see the
`-mmcu` list in the
[avr-libc documentation](http://www.nongnu.org/avr-libc/user-manual/).
For a board that differs in more than the MCU, a
[board definition](../../../core/custom-platforms-and-boards/creating-board.md)
of your own is the better fix.

Find the default of a board on its page in [Boards](/hardware/boards), or with
`pio boards --json-output <board_id>`, under `build.mcu`.

## Example

An Arduino Uno clone with an ATmega328 instead of an ATmega328P:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
board_build.mcu = atmega328
```

The build then compiles with `-mmcu=atmega328`, and the `HARDWARE` line of
`pio run` shows `ATMEGA328`.

## See also

- [`board_build.f_cpu`](./board-build-f-cpu.md)
