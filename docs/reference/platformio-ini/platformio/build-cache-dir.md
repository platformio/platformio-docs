---
description: "A cache of compiled files that PlatformIO reuses when it builds the same code with the same flags again (platformio.ini option build_cache_dir)."
---

# `build_cache_dir`

- **Type:** Path
- **Multiple values:** No
- **Environment variable:** [`PLATFORMIO_BUILD_CACHE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_BUILD_CACHE_DIR), overrides the value in `platformio.ini`

A folder where [PlatformIO Core (CLI)](../../../core/index.md) keeps a copy of
every file it compiles or links (objects, libraries, firmware). Before it
compiles a file, it looks there for the result of the same build and copies it
instead.

PlatformIO reuses a cached object file only when its source file and every
flag of its build are the same, so a cache doesn't change what you build.
Without `build_cache_dir`, there is no shared cache: each environment compiles
everything in its own [`build_dir`](./build-dir.md).

## Examples

The cache pays off when the same environment is built again from clean: after
`pio run -t clean`, after switching Git branches back and forth, or on a CI
runner that starts from a fresh checkout at the same path. The cache is keyed
on the compiler command, which includes the project's absolute path, so a copy
of the project in another folder doesn't reuse it.

```ini
[platformio]
build_cache_dir = .pio/build-cache

[env:nucleo_f401re]
platform = ststm32
framework = stm32cube
board = nucleo_f401re
```

Different boards or build flags give different commands, so environments of
one project rarely share cached objects with each other.

In CI, set it with the environment variable and keep the folder between runs,
for example with `actions/cache` on GitHub Actions:

```yaml
- uses: actions/cache@v6
  with:
    path: ~/.cache/pio-build
    key: ${{ runner.os }}-pio-build-${{ github.sha }}
    restore-keys: ${{ runner.os }}-pio-build-
- run: pio run
  env:
    PLATFORMIO_BUILD_CACHE_DIR: ~/.cache/pio-build
```

The key changes with each commit, so each run saves its cache and the next run
starts from the newest one.

:::note

The cache grows with every new build configuration and is never cleaned up by
PlatformIO. Delete the folder when it gets too big.

:::
