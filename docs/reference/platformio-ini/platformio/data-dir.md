---
description: "A data directory to store contents which can be uploaded to file system (SPIFFS, etc.) (platformio.ini option data_dir)."
---

# `data_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/data`
- **Environment variable:** [`PLATFORMIO_DATA_DIR`](../../environment-variables.md#envvar-PLATFORMIO_DATA_DIR), overrides the value in `platformio.ini`

This directory contains the files used to build a filesystem image. By
default, PlatformIO uses the `data` folder at the root of the project.
See [Using Filesystem](/hardware/platforms/espressif8266#platform-espressif-uploadfs).

## Use a different data directory for each environment

Keep `data_dir` in the `[platformio]` section. Use `${PIOENV}` in the
path to select a directory by the active environment's name:

```ini
[platformio]
data_dir = ${PROJECT_DIR}/data-${PIOENV}
```

If your project defines `[env:wifi]` and `[env:bluetooth]`, put their
filesystem files in `data-wifi/` and `data-bluetooth/`, respectively.
Both directories are relative to the project root.
