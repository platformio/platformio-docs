---
description: Grow a platformio.ini from one board to several boards and build variants with [env], extends and default_envs.
---

# From one board to a build matrix

A project often starts with one board and later needs more: another board, a
debug build, a variant with a feature switched off. This page grows one
`platformio.ini` step by step, so that each setting is written once.

## 1. One board

```ini
[env:esp32dev]
platform = espressif32 @ ^9.0.0
board = esp32dev
framework = arduino
monitor_speed = 115200
lib_deps = bblanchon/ArduinoJson @ ^7.4.3
```

## 2. A second board

Move what both boards share into [`[env]`](../../../reference/platformio-ini/env/index.md#common-env).
Every `[env:NAME]` section starts from it and sets only what differs:

```ini
[env]
framework = arduino
monitor_speed = 115200
lib_deps = bblanchon/ArduinoJson @ ^7.4.3

[env:esp32dev]
platform = espressif32 @ ^9.0.0
board = esp32dev

[env:esp32-s3]
platform = espressif32 @ ^9.0.0
board = esp32-s3-devkitc-1
```

`pio run` now builds both; `pio run -e esp32-s3` builds one.

## 3. Variants of one board

A variant is an environment that [extends](../../../reference/platformio-ini/env/extends.md)
another and changes a few options. Here a debug build and a build without
Wi-Fi:

```ini
[env]
framework = arduino
monitor_speed = 115200
lib_deps = bblanchon/ArduinoJson @ ^7.4.3

[env:esp32dev]
platform = espressif32 @ ^9.0.0
board = esp32dev
build_flags = -D FEATURE_WIFI=1

[env:esp32dev_debug]
extends = env:esp32dev
build_type = debug

[env:esp32dev_nowifi]
extends = env:esp32dev
build_flags = -D FEATURE_WIFI=0
```

Each environment builds in its own folder, so switching between them doesn't
rebuild everything. A value set in an environment replaces the inherited one:
`esp32dev_nowifi` gets `-D FEATURE_WIFI=0` only. To add to an inherited list
instead, include it, as in `build_flags = ${env:esp32dev.build_flags} -D LOG_LEVEL=3`.

## 4. What a plain `pio run` builds

With many environments, building all of them on every `pio run` is slow.
[`default_envs`](../../../reference/platformio-ini/platformio/default-envs.md)
names the ones you work with; CI can still build everything with one `-e` per
environment:

```ini
[platformio]
default_envs = esp32dev
```

## Check the result

[`pio project config`](../../../reference/cli/pio-project/config.md) prints
every environment as PlatformIO reads it, with inherited values filled in:

```bash
pio project config --lint
pio project config
```

```text
env:esp32dev_nowifi
-------------------
extends        =  env:esp32dev
build_flags    =  -D FEATURE_WIFI=0
platform       =  espressif32 @ ^9.0.0
board          =  esp32dev
framework      =  arduino
monitor_speed  =  115200
lib_deps       =  bblanchon/ArduinoJson @ ^7.4.3
```
