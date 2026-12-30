---
description: "The folder where PlatformIO Core caches downloads and registry responses (platformio.ini option cache_dir)."
---

# `cache_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${platformio.core_dir}/.cache`
- **Environment variable:** [`PLATFORMIO_CACHE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_CACHE_DIR), overrides the value in `platformio.ini`

The folder where [PlatformIO Core (CLI)](../../../core/index.md) keeps
downloaded package archives and responses of the
[PlatformIO Registry](https://registry.piolabs.com), so that it doesn't
download them again. Deleting it is safe; PlatformIO downloads what it needs
again. To empty it, run
[`pio system prune --cache`](../../cli/pio-system/prune.md#cmdoption-pio-system-prune-cache).

This cache holds downloads only. The cache of compiled files is
[`build_cache_dir`](./build-cache-dir.md).

## Example

The cache is shared by all projects, so set it for the whole machine with the
environment variable rather than in `platformio.ini`. On a CI runner, point it
to a folder that the runner keeps between jobs:

```bash
export PLATFORMIO_CACHE_DIR=/var/cache/platformio-downloads
pio run
```

In `platformio.ini`:

```ini
[platformio]
cache_dir = /var/cache/platformio-downloads

[env:uno]
platform = atmelavr
board = uno
framework = arduino
```
