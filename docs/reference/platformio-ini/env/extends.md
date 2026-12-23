---
description: "Inherit configuration from other sections or build environments (platformio.ini option extends)."
---

# `extends`

- **Type:** String
- **Multiple values:** Yes

Copies the options of other sections into this one. List the sections
separated by `, ` or one per line; they can be environments (`env:release`) or
your own sections (`[common]`). A section you extend can extend others itself.

When the same option is set in several places, PlatformIO takes the first one
it finds, in this order:

1. The section itself.
2. The sections in `extends`, the last listed first.
3. The shared [`[env]`](./index.md#common-env) section.

The value found replaces the others; values are not joined. To combine values,
such as two lists of `lib_deps`, use [interpolation](../interpolation.md)
instead. Run `pio project config` to see the result.

## Example

```ini
[strict_ldf]
lib_ldf_mode = chain+
lib_compat_mode = strict

[esp32_base]
platform = platformio/espressif32 @ ^9.0.0
framework = arduino

[env:release]
extends = esp32_base, strict_ldf
board = esp32dev
build_flags = -D RELEASE

[env:debug]
extends = env:release
build_type = debug
build_flags = -D DEBUG
```

`env:debug` gets every option of `env:release`, `esp32_base` and `strict_ldf`;
only `build_flags` is its own.

## Same option in several sections {#same-option}

```ini
[env]
platform = teensy
framework = arduino
board = teensy41

[mqtt]
lib_deps =
    knolleary/PubSubClient @ ^2.8
    bblanchon/ArduinoJson @ ^7.4.3

[logging]
lib_deps =
    thijse/ArduinoLog @ ^1.1.1

[env:only_logging]
; lib_deps comes from [logging] only: the last listed section wins
extends = mqtt, logging

[env:both]
; join the two lists with interpolation
lib_deps =
    ${mqtt.lib_deps}
    ${logging.lib_deps}
```
