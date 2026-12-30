---
description: "Build flags for the project's own source code only, not for libraries (platformio.ini option build_src_flags)."
---

# `build_src_flags`

- **Type:** String
- **Multiple values:** Yes
- **Environment variable:** [`PLATFORMIO_BUILD_SRC_FLAGS`](../../environment-variables.md#envvar-PLATFORMIO_BUILD_SRC_FLAGS), appended to the values in `platformio.ini`
- **Deprecated name:** `src_build_flags` (still accepted, with a warning)

Flags for your own code: the files in [`src_dir`](../platformio/src-dir.md)
and, when you run [`pio test`](../../cli/pio-test.md), the test code in
[`test_dir`](../platformio/test-dir.md). They take the same values as
[`build_flags`](./build-flags.md), but don't reach libraries, the framework or
the other dependencies.

Use it for flags that you want on your code but that the third-party code
would fail on, such as strict warnings.

| Option | Your code | Libraries and framework |
| --- | --- | --- |
| [`build_flags`](./build-flags.md) | Yes | Yes |
| `build_src_flags` | Yes | No |
| [`build_unflags`](./build-unflags.md) | Removes flags | Removes flags |

## Example

Treat warnings as errors in your own code while libraries build with their
usual warnings:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
lib_deps = bblanchon/ArduinoJson @ ^7.4.3
build_src_flags =
  -Wall
  -Wextra
  -Werror
```

:::note

A macro defined here is not visible to libraries. When a library header reads
a macro, such as a configuration switch, define it in `build_flags`, or the
library and your code are compiled with different settings.

:::
