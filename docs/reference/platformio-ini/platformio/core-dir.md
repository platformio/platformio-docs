---
description: "PlatformIO Core location where it keeps installed development platforms, packages, global libraries, and other internal information (platformio.ini option core_dir)."
---

# `core_dir`

- **Type:** Path
- **Multiple values:** No
- **Environment variable:** [`PLATFORMIO_CORE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_CORE_DIR), overrides the value in `platformio.ini`
- **Deprecated name:** `home_dir` (still accepted, with a warning)

The core_dir variable points out the directory used for all development platform packages (toolchains, frameworks, SDKs, upload and debug tools), global libraries for [Library Dependency Finder (LDF)](../../../core/libraries/ldf.md), and other PlatformIO Core service data. The size of this folder will depend on the number of installed development platforms.

The default value is the user's home directory:

- Unix `~/.platformio`
- Windows `%HOMEPATH%\.platformio`

## Examples

```ini
[platformio]
core_dir = /opt/platformio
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
