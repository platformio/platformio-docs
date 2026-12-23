---
description: "The name of the project in the IDE projects that pio project init generates (platformio.ini option name)."
---

# `name`

- **Type:** String
- **Multiple values:** No
- **Default:** the name of the project folder

The name of the project. [`pio project init --ide`](../../cli/pio-project/init.md)
uses it as the project name in the files that it generates for Eclipse,
NetBeans and Code::Blocks. PlatformIO doesn't use it for a build, and
[PlatformIO Home](../../../ide/platformio-home.md) shows the folder of the
project instead.

## Example

```ini
[platformio]
name = weather-station

[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
```
