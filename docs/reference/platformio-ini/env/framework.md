---
description: "The frameworks an environment builds with, such as Arduino or ESP-IDF (platformio.ini option framework)."
---

# `framework`

- **Type:** String
- **Multiple values:** Yes

The [frameworks](../../../hardware/frameworks/index.md) to build with, such
as `arduino`, `espidf`, `zephyr` or `stm32cube`. The board must support each
of them: the board's page in the [Boards](/hardware/boards) catalog lists its
frameworks, and so does `pio boards --json-output <board_id>`.

Without `framework`, PlatformIO builds only your code and the libraries, with
the toolchain of the development platform: a bare-metal project.

## Examples

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
```

Some development platforms combine two frameworks. Espressif 32 can build
the Arduino core as a component of ESP-IDF, so you can use Arduino libraries
and the ESP-IDF API in one project:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino, espidf
```

See the `espidf-arduino-*` examples on the
[Espressif 32 platform](../../../hardware/platforms/espressif32.mdx) page for
complete projects.
