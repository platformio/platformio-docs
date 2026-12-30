---
description: "The folder where PlatformIO keeps the build files and installed libraries of a project, .pio by default (platformio.ini option workspace_dir)."
---

# `workspace_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/.pio`
- **Environment variable:** [`PLATFORMIO_WORKSPACE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_WORKSPACE_DIR), overrides the value in `platformio.ini`

The folder where PlatformIO keeps what it creates for a project: the build
files in [`build_dir`](./build-dir.md) and the libraries of
[`lib_deps`](../env/lib-deps.md) in [`libdeps_dir`](./libdeps-dir.md). Both
default to subfolders of `workspace_dir`. You can delete the folder at any
time; PlatformIO creates it again on the next build. Leave it out of version
control: add `.pio` to `.gitignore`.

## Example

Keep the workspace out of a project folder that a cloud drive synchronizes:

```ini
[platformio]
workspace_dir = /tmp/pio-workspaces/weather-station

[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
```

The build files are then in `/tmp/pio-workspaces/weather-station/build`, the
libraries in `/tmp/pio-workspaces/weather-station/libdeps`. Give each project
its own folder.
