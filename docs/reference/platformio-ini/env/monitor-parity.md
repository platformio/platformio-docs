---
description: "The parity bit of the serial port that the serial monitor opens (platformio.ini option monitor_parity)."
---

# `monitor_parity`

- **Type:** String: `N`, `E`, `O`, `S`, `M`
- **Multiple values:** No
- **Default:** `N`

The parity of the serial port that
[`pio device monitor`](../../cli/pio-device/monitor.md) opens: `N` (none),
`E` (even), `O` (odd), `S` (space) or `M` (mark). It must match the UART
setup of the device, or the monitor shows garbage. Most firmware uses 8 data
bits, no parity and 1 stop bit (8N1), the default. The `--parity` option of
the monitor overrides it.

## Example

A firmware that opens its port with even parity, `Serial.begin(9600, SERIAL_8E1)`:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
monitor_speed = 9600
monitor_parity = E
```

The monitor shows the settings when it starts, such as
`--- Terminal on /dev/ttyACM0 | 9600 8-E-1`.
