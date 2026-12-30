---
description: "The baud rate of the serial monitor, which must match the rate of the firmware (platformio.ini option monitor_speed)."
---

# `monitor_speed`

- **Type:** Integer
- **Multiple values:** No
- **Default:** `9600`
- **Deprecated name:** `monitor_baud` (still accepted, with a warning)

A monitor speed ([baud rate](http://en.wikipedia.org/wiki/Baud)). See [`pio device monitor --baud`](../../cli/pio-device/monitor.md#cmdoption-pio-device-monitor-b).

## Example

The firmware opens its serial port with `Serial.begin(115200)`:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
```
