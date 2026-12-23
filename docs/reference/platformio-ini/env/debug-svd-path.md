---
description: "An SVD file that describes the peripheral registers of the MCU, for the debugger's peripheral view (platformio.ini option debug_svd_path)."
---

# `debug_svd_path`

- **Type:** Path to a file
- **Multiple values:** No
- **Default:** the board's `debug.svd_path`

A [CMSIS System View Description (SVD)](https://www.keil.com/pack/doc/CMSIS/SVD/html/svd_Format_pg.html)
file: an XML description of the peripheral registers of an MCU. The debugger
of PlatformIO IDE reads it to show the peripherals and their registers, by
name and bit field, during a debug session.

Many board definitions name an SVD file in `debug.svd_path`, and the
development platform ships it. Set `debug_svd_path` for a board without one,
or to use another file, such as a newer one from the vendor of the MCU. A
relative path is relative to the project folder. The file must exist, or
PlatformIO stops with an error.

In VS Code, PlatformIO IDE writes the path into the debug configuration,
`.vscode/launch.json`.

## Example

An SVD file from ST, kept in the project:

```text
project/
├── platformio.ini
├── src/
└── svd/
    └── STM32F401.svd
```

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_svd_path = svd/STM32F401.svd
```
