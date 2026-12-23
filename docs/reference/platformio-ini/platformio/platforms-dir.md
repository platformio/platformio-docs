---
description: "The folder where PlatformIO installs development platforms (platformio.ini option platforms_dir)."
---

# `platforms_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${platformio.core_dir}/platforms`
- **Environment variable:** [`PLATFORMIO_PLATFORMS_DIR`](../../environment-variables.md#envvar-PLATFORMIO_PLATFORMS_DIR), overrides the value in `platformio.ini`

The folder where PlatformIO installs
[development platforms](../../../hardware/platforms/index.md): their build
scripts and board definitions. The toolchains and frameworks of the platforms
go to [`packages_dir`](./packages-dir.md).

## Example

Use a set of platforms that is kept apart from the ones of the machine, for
example to try new platform versions:

```ini
[platformio]
platforms_dir = /opt/platformio-next/platforms
packages_dir = /opt/platformio-next/packages

[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
```
