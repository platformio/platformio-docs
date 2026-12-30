---
description: "The folder of global libraries that the Library Dependency Finder of every project searches; deprecated (platformio.ini option globallib_dir)."
---

# `globallib_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${platformio.core_dir}/lib`
- **Environment variable:** [`PLATFORMIO_GLOBALLIB_DIR`](../../environment-variables.md#envvar-PLATFORMIO_GLOBALLIB_DIR), overrides the value in `platformio.ini`

:::warning

Global libraries are deprecated. A project that depends on them builds only
on a machine where someone installed the same libraries. Declare the
libraries of each project with [`lib_deps`](../env/lib-deps.md) instead.

:::

The folder of global libraries: libraries that the
[Library Dependency Finder (LDF)](../../../core/libraries/ldf.md) of every
project searches, after [`lib_dir`](./lib-dir.md) and the libraries of
[`lib_deps`](../env/lib-deps.md), and before the libraries of the
frameworks. `pio pkg install --global --library <spec>` installs libraries
here.

## Example

Move the global libraries of a machine to a shared folder:

```bash
export PLATFORMIO_GLOBALLIB_DIR=/opt/platformio/lib
```

In `platformio.ini`, for one project:

```ini
[platformio]
globallib_dir = /opt/platformio/lib

[env:uno]
platform = atmelavr
board = uno
framework = arduino
```
