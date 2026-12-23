---
description: "A short description of the project, shown in the project list of PlatformIO Home (platformio.ini option description)."
---

# `description`

- **Type:** String
- **Multiple values:** No

A short description of the project. [PlatformIO Home](../../../ide/platformio-home.md)
shows it in its list of projects and lets you edit it there. PlatformIO
doesn't use it for a build.

## Example

```ini
[platformio]
description = Weather station: BME280 readings to MQTT over Wi-Fi

[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
```
