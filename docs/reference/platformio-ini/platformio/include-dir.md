---
description: "The folder of the project's own header files, on the include path of the project's sources (platformio.ini option include_dir)."
---

# `include_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/include`
- **Environment variable:** [`PLATFORMIO_INCLUDE_DIR`](../../environment-variables.md#envvar-PLATFORMIO_INCLUDE_DIR), overrides the value in `platformio.ini`

The folder of the project's header files. PlatformIO adds it to the include
path (`-I`) when it compiles the sources of the project in
[`src_dir`](./src-dir.md) and the tests in [`test_dir`](./test-dir.md). The
libraries in [`lib_dir`](./lib-dir.md) don't see it: give a library its own
headers.

For more include folders, add `-I` flags to
[`build_flags`](../env/build-flags.md).

## Example

A project that keeps its headers in `headers/`:

```text
project/
├── headers/
│   └── config.h
├── platformio.ini
└── src/
    └── main.c
```

```ini
[platformio]
include_dir = headers

[env:native]
platform = native
```

`src/main.c` includes the header with `#include "config.h"`.
