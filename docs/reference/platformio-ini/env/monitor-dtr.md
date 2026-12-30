---
description: "The state of the DTR line of the serial port when the serial monitor opens it (platformio.ini option monitor_dtr)."
---

# `monitor_dtr`

- **Type:** Integer: `0` or `1`
- **Multiple values:** No

The state that [`pio device monitor`](../../cli/pio-device/monitor.md) sets on
the DTR (Data Terminal Ready) line of the serial port before it opens the port: `1`
for active, `0` for inactive. Without the option, the monitor opens the port
with the line active. The `--dtr` option of the monitor overrides it.

Many boards wire the RTS and DTR lines of their USB-to-serial chip
to the reset and boot pins of the MCU, so that the upload
tool can reset the MCU into its bootloader. ESP32 and ESP8266 boards use RTS
for reset (`EN`) and DTR for the boot mode (`GPIO0`). On such a board, the
state of the two lines decides whether the MCU runs, stays in reset or starts
its bootloader when the monitor connects. Set this option and
[`monitor_rts`](./monitor-rts.md) together.

## Example

An ESP32 board that resets, or doesn't start, when the monitor connects:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
monitor_rts = 0
monitor_dtr = 0
```

The auto-reset circuit of these boards holds the MCU in reset while RTS is
active and DTR inactive, and selects the bootloader while DTR is active and
RTS inactive. With both lines inactive, the firmware runs while you watch
its output.
