---
description: "The folder where PlatformIO keeps the object files, libraries and firmware that it builds, one subfolder per environment (platformio.ini option build_dir)."
---

# `build_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${platformio.workspace_dir}/build`
- **Environment variable:** [`PLATFORMIO_BUILD_DIR`](../../environment-variables.md#envvar-PLATFORMIO_BUILD_DIR), overrides the value in `platformio.ini`

The folder where [`pio run`](../../cli/pio-run.md) writes what it builds: the
object files, the static libraries and the firmware, in one subfolder per
environment, such as `.pio/build/uno/firmware.hex`.

The folder is a cache: PlatformIO deletes it and builds from scratch when
`platformio.ini` changes, when the set of source and header files of the
project changes, or after an update of PlatformIO Core. You can delete it at
any time. `pio run -t clean` deletes the build files of an environment.

:::warning

Don't keep your own files in `build_dir`: PlatformIO overwrites or deletes
them.

:::

## Example

Keep the build files out of a folder that a cloud drive or the file indexer
of the IDE watches:

```ini
[platformio]
build_dir = /tmp/pio-build/blink

[env:uno]
platform = atmelavr
board = uno
framework = arduino
```

The firmware is then `/tmp/pio-build/blink/uno/firmware.hex`. Give each
project its own folder: two projects with the same `build_dir` delete each
other's files. To move all the files that PlatformIO writes into a project,
the libraries too, set [`workspace_dir`](./workspace-dir.md) instead.
