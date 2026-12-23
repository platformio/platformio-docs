---
description: "The folder where PlatformIO installs toolchains, frameworks and tools, the packages of development platforms (platformio.ini option packages_dir)."
---

# `packages_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${platformio.core_dir}/packages`
- **Environment variable:** [`PLATFORMIO_PACKAGES_DIR`](../../environment-variables.md#envvar-PLATFORMIO_PACKAGES_DIR), overrides the value in `platformio.ini`

The folder where PlatformIO installs the packages that
[development platforms](../../../hardware/platforms/index.md) need:
toolchains, [frameworks](../../../hardware/frameworks/index.md), SDKs, and
upload and debug tools. All projects that use the same `packages_dir` share
them. It is the biggest folder of [`core_dir`](./core-dir.md).

## Example

Keep packages on another disk, and the rest of `core_dir` in the home
folder:

```bash
export PLATFORMIO_PACKAGES_DIR=/mnt/data/platformio/packages
```

Or in `platformio.ini`:

```ini
[platformio]
packages_dir = /mnt/data/platformio/packages

[env:uno]
platform = atmelavr
board = uno
framework = arduino
```
