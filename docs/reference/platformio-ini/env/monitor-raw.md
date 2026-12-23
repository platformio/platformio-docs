---
description: "Print the bytes that the device sends as they come, without decoding, filters or line-ending changes (platformio.ini option monitor_raw)."
---

# `monitor_raw`

- **Type:** Boolean: `yes` or `no`
- **Multiple values:** No
- **Default:** `no`

Whether [`pio device monitor`](../../cli/pio-device/monitor.md) writes the
bytes it receives straight to the terminal. With `yes`, the monitor doesn't
decode them with [`monitor_encoding`](./monitor-encoding.md) and doesn't
apply [`monitor_filters`](./monitor-filters.md) or the line ending of
[`monitor_eol`](./monitor-eol.md) to them.

Use it for a firmware that sends ANSI escape sequences, such as colors or a
cursor-based screen. The default filter of the monitor shows control
characters, the escape character of these sequences included, as visible
symbols such as `␛`, so the terminal never acts on them. The `direct`
[filter](./monitor-filters.md) passes them too, but keeps the decoding. What
you type still goes through the line ending of `monitor_eol`. The `--raw` option
of the monitor turns it on for one session.

## Example

An ESP-IDF firmware that colors its log output:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = espidf
monitor_speed = 115200
monitor_raw = yes
```
