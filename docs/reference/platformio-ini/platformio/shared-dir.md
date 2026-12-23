---
description: "A project folder that the deprecated Remote Development service copies to the remote machine (platformio.ini option shared_dir)."
---

# `shared_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/shared`
- **Environment variable:** [`PLATFORMIO_SHARED_DIR`](../../environment-variables.md#envvar-PLATFORMIO_SHARED_DIR), overrides the value in `platformio.ini`

A folder of the project that
[Remote Development](../../../resources/deprecated/pio-remote/index.md), now
deprecated, copies to the remote machine, for files that a remote build or
test needs, such as [`extra_scripts`](../env/extra-scripts.md).

What `pio remote run` and `pio remote test` copy:

- always: `platformio.ini`, `shared_dir` and [`boards_dir`](./boards-dir.md);
  for `pio remote test`, also [`test_dir`](./test-dir.md);
- with [`--force-remote`](../../../resources/deprecated/pio-remote/cli/run.md#cmdoption-pio-remote-run-r),
  which builds on the remote machine: [`lib_dir`](./lib-dir.md),
  [`include_dir`](./include-dir.md) and [`src_dir`](./src-dir.md), and
  [`data_dir`](./data-dir.md) for the `buildfs` and `uploadfs` targets.

## Example

```text
project/
├── platformio.ini
├── shared/
│   └── upload_hook.py
└── src/
```

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
extra_scripts = shared/upload_hook.py
```
