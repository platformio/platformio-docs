---
description: "The line ending that Enter sends to the device in the serial monitor: CR, LF or CR+LF (platformio.ini option monitor_eol)."
---

# `monitor_eol`

- **Type:** String: `CR`, `LF`, `CRLF`
- **Multiple values:** No
- **Default:** `CRLF`

The end-of-line characters that [`pio device monitor`](../../cli/pio-device/monitor.md)
sends when you press Enter:

- `CRLF`: carriage return and line feed, `\r\n`.
- `LF`: line feed, `\n`.
- `CR`: carriage return, `\r`. The monitor also shows a received `\r` as a
  new line, for a device that ends its lines with `\r` only.

Match the line ending that the firmware expects when it reads a command line.
A firmware that reads up to `\n`, such as one that calls
`Serial.readStringUntil('\n')`, gets a stray `\r` at the end of each line
with the default `CRLF`. The `--eol` option of the monitor overrides it.

## Example

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
monitor_speed = 115200
monitor_eol = LF
```
