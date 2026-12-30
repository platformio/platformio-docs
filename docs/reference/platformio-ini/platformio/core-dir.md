---
description: "The folder where PlatformIO Core keeps its development platforms, packages, global libraries and settings (platformio.ini option core_dir)."
---

# `core_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `~/.platformio`
- **Environment variable:** [`PLATFORMIO_CORE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_CORE_DIR), overrides the value in `platformio.ini`
- **Deprecated name:** `home_dir` (still accepted, with a warning)

The core_dir variable points out the directory used for all development platform packages (toolchains, frameworks, SDKs, upload and debug tools), global libraries for [Library Dependency Finder (LDF)](../../../core/libraries/ldf.md), and other PlatformIO Core service data. The size of this folder will depend on the number of installed development platforms.

The default is the `.platformio` folder in the home folder of the user:
`~/.platformio` on macOS and Linux, `%USERPROFILE%\.platformio` on Windows.
On Windows, PlatformIO uses `.platformio` at the root of that drive instead,
such as `C:\.platformio`, when that folder exists.

## Examples

```ini
[platformio]
core_dir = /opt/platformio

[env:uno]
platform = atmelavr
board = uno
framework = arduino
```

Most often you set it for a whole machine instead, with the
[`PLATFORMIO_CORE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_CORE_DIR)
environment variable. On a CI runner, for example, point it to a folder that
the runner keeps between jobs, so that toolchains and frameworks are
downloaded once:

```bash
export PLATFORMIO_CORE_DIR=/var/cache/platformio
pio run
```

Every project that runs with the same `core_dir` shares its installed
platforms and packages.
