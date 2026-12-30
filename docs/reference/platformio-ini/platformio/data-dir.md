---
description: "The project folder whose files PlatformIO packs into a file system image for the flash memory, such as SPIFFS or LittleFS (platformio.ini option data_dir)."
---

# `data_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/data`
- **Environment variable:** [`PLATFORMIO_DATA_DIR`](../../environment-variables.md#envvar-PLATFORMIO_DATA_DIR), overrides the value in `platformio.ini`

The folder of the project with the files for the file system in the flash
memory of the target device, such as web pages, certificates or
configuration files. Development platforms that support a file system image,
such as [Espressif 32](/hardware/platforms/espressif32) and
[Espressif 8266](/hardware/platforms/espressif8266), pack the files of this
folder into an image with the `buildfs` target and upload it with
`uploadfs`. The type of the file system (SPIFFS, LittleFS or FAT) comes from
the board or from `board_build.filesystem`.

The image doesn't change the firmware: upload both, the firmware with
`pio run -t upload`.

## Example

```text
project/
├── platformio.ini
├── src/
│   └── main.cpp
└── web/
    ├── index.html
    └── style.css
```

```ini
[platformio]
data_dir = web

[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
board_build.filesystem = littlefs
```

Build and upload the image:

```bash
pio run -t uploadfs
```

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
