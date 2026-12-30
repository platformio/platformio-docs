---
description: "The text encoding that the serial monitor uses to decode what the device sends and encode what you type (platformio.ini option monitor_encoding)."
---

# `monitor_encoding`

- **Type:** String
- **Multiple values:** No
- **Default:** `UTF-8`

The text encoding of the serial data in
[`pio device monitor`](../../cli/pio-device/monitor.md): the monitor decodes
the bytes it receives with it and encodes the characters you type with it.
The value is the name of a Python codec, such as `UTF-8`, `Latin-1` or
`cp1251`. The monitor shows bytes that aren't valid in the encoding as `�`.
The `--encoding` option of the monitor overrides it.

The encoding `hexlify` shows each received byte as two hex digits, for a
device that sends binary data. To see the bytes as they come, with no
decoding at all, use [`monitor_raw`](./monitor-raw.md) instead.

## Example

A device that sends text in ISO 8859-1 (Latin-1), where the degree sign `°`
is the single byte `0xB0`:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
monitor_speed = 9600
monitor_encoding = Latin-1
```

A device that sends binary frames:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
monitor_encoding = hexlify
```
