---
description: "The serial port, drive, IP address or pattern that the upload tool uploads the firmware to (platformio.ini option upload_port)."
---

# `upload_port`

- **Type:** String
- **Multiple values:** No
- **Environment variable:** [`PLATFORMIO_UPLOAD_PORT`](../../environment-variables.md#envvar-PLATFORMIO_UPLOAD_PORT), overrides the value in `platformio.ini`

This option is used by "uploader" tool when sending firmware to board via `upload_port`. For example,

- `/dev/ttyUSB0` - Serial port (Unix-based OS)
- `COM3` - Serial port (Windows OS)
- `192.168.0.13` - IP address when using OTA
- `/media/disk` - physical path to media disk/flash drive ([Mbed](/hardware/frameworks/mbed) enabled boards)
- `D:` - physical path to media disk/flash drive (Windows OS).

With no `upload_port`, PlatformIO detects the port.

To list the serial ports, run [pio device list](../../cli/pio-device/list.md).

Note that you can use patterns:

| Pattern | Meaning |
|---|---|
| `*` | matches everything |
| `?` | matches any single character |
| `[seq]` | matches any character in seq |
| `[!seq]` | matches any character not in seq |

## Example

```ini
[env:uno]
platform = atmelavr
framework = arduino
; any port that starts with /dev/ttyUSB
upload_port = /dev/ttyUSB*

; COM1 or COM3
upload_port = COM[13]
```
