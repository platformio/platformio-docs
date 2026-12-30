---
description: "Filters that transform the output of the serial monitor, such as time stamps, hex dumps or logging to a file (platformio.ini option monitor_filters)."
---

# `monitor_filters`

- **Type:** String
- **Multiple values:** Yes

Apply filters and text transformation for device output. See available filters at [Filters](../../cli/pio-device/monitor.md#cmd-device-monitor-filters).

## Example

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
monitor_speed = 115200
monitor_filters =
  default   ; Replace typical terminal control codes in the input
  time      ; Add a time stamp with milliseconds to each new line
  log2file  ; Log the output to logs/device-monitor-<date>-<time>.log in the project folder
```
