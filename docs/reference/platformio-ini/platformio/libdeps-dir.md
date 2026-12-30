---
description: "The folder where PlatformIO installs the libraries of lib_deps, one subfolder per environment (platformio.ini option libdeps_dir)."
---

# `libdeps_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${platformio.workspace_dir}/libdeps`
- **Environment variable:** [`PLATFORMIO_LIBDEPS_DIR`](../../environment-variables.md#envvar-PLATFORMIO_LIBDEPS_DIR), overrides the value in `platformio.ini`

The folder where PlatformIO installs the libraries that
[`lib_deps`](../env/lib-deps.md) declares, in one subfolder per environment,
such as `.pio/libdeps/esp32dev/ArduinoJson`. PlatformIO installs missing
libraries before each build; `pio run -t fullclean` deletes the libraries of
an environment with its build files.

Don't edit the libraries in this folder: an update or a new install of the
library overwrites your changes. To change a library, copy it into
[`lib_dir`](./lib-dir.md).

## Example

On a CI runner, keep the installed libraries in a folder that the runner
caches between jobs:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
lib_deps = bblanchon/ArduinoJson@7.4.3
```

```bash
export PLATFORMIO_LIBDEPS_DIR=$HOME/.cache/pio-libdeps
pio run
```

The library is then in `~/.cache/pio-libdeps/esp32dev/ArduinoJson`.
