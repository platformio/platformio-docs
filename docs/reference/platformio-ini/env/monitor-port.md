---
description: "The serial port, pattern or URL that the serial monitor opens (platformio.ini option monitor_port)."
---

# `monitor_port`

- **Type:** String
- **Multiple values:** No

Port, a number or a device name, or valid [URL Handlers](https://pyserial.readthedocs.io/en/latest/url_handlers.html).

To list the serial ports, run [pio device list](../../cli/pio-device/list.md).

Note that you can use patterns for serial ports:

| Pattern | Meaning |
|---|---|
| `*` | matches everything |
| `?` | matches any single character |
| `[seq]` | matches any character in seq |
| `[!seq]` | matches any character not in seq |

## Example

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
monitor_port = /dev/ttyUSB1
```

Other values:

- `monitor_port = COM[13]`: on Windows, `COM1` or `COM3`, whichever exists.
- `monitor_port = /dev/cu.usbserial-*`: on macOS, the first USB-to-serial
  adapter.
- `monitor_port = socket://192.168.1.50:4444`: a serial port that a server
  on the network shares over TCP.
