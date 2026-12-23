---
description: Reference of platformio.ini, the PlatformIO project configuration file - syntax, sections and options.
---

# platformio.ini

`platformio.ini` is the project configuration file. Every PlatformIO project
has one in its root directory. It declares the
[project environments](./env/index.md) (the boards, frameworks and build
settings the project targets) and the project-wide settings, so that the
project builds the same way on every machine.

## Syntax {#syntax}

`platformio.ini` is an [INI file](https://en.wikipedia.org/wiki/INI_file): it
consists of sections, each starting with a `[header]`, and `name = value`
options within them.

- Lines that start with `;` or `#` are comments. A `;` preceded by whitespace
  starts an inline comment.
- Options that accept multiple values take them either on one line separated
  by `, ` (a comma and a space), or one value per line, with each continuation
  line indented:

  ```ini
  lib_deps = bblanchon/ArduinoJson, knolleary/PubSubClient

  lib_deps =
      bblanchon/ArduinoJson
      knolleary/PubSubClient
  ```

- Values can reference other options and environment variables with
  `${section.option}` and `${sysenv.NAME}`. See
  [Interpolation of values](./interpolation.md).

## Sections {#sections}

| Section | Purpose |
| --- | --- |
| [`[platformio]`](./platformio/index.md) | Project-wide settings: [generic options](./platformio/generic-options.md) and [directories](./platformio/directory-options.md) |
| [`[env]`](./env/index.md#common-env) | Options shared by all environments |
| [`[env:NAME]`](./env/index.md#working-env-name) | A project environment |
| Any other name, such as `[common]` | Your own values, to reuse with `${common.option}` |

To check how PlatformIO reads your file, run
[`pio project config`](../cli/pio-project/config.md); add `--lint` to find
errors.

## Example {#example}

More examples: [platformio.ini examples](../../core/projects/examples.md),
[configuration recipes](../../core/projects/recipes/index.md)
and the [tutorials](../../get-started/tutorials/index.md).

```ini
[platformio]
default_envs = nodemcuv2

; Options shared by every [env:NAME] below
[env]
framework = arduino
build_flags =
    -D VERSION=1.2.3
lib_deps =
    bblanchon/ArduinoJson @ ^7.4.3
    knolleary/PubSubClient @ ^2.8
test_ignore = test_desktop

[env:nodemcuv2]
platform = espressif8266 @ ^4.2.1
board = nodemcuv2
build_flags =
    ${env.build_flags}
    '-D WIFI_SSID="${sysenv.WIFI_SSID}"'
    '-D WIFI_PASS="${sysenv.WIFI_PASS}"'
lib_deps =
    ${env.lib_deps}
    esp32async/ESPAsyncTCP @ ^2.0.0
monitor_speed = 115200
monitor_filters = esp8266_exception_decoder

[env:bluepill_f103c8]
platform = ststm32 @ ^20.1.0
board = bluepill_f103c8
upload_protocol = jlink
debug_tool = jlink
```

What it does:

- `pio run` builds only `nodemcuv2`, the [default environment](./platformio/default-envs.md);
  `pio run -e bluepill_f103c8` builds the other one.
- Both environments get `framework`, `lib_deps` and `test_ignore` from
  [`[env]`](./env/index.md#common-env). `nodemcuv2` sets its own `build_flags`
  and `lib_deps`, so it includes the shared values with `${env.build_flags}`
  and `${env.lib_deps}`: a value set in an environment replaces the shared one.
- The Wi-Fi credentials come from system environment variables, so they stay
  out of the file; see [Keep secrets out of `platformio.ini`](./interpolation.md#keep-secrets-out).
- Platforms and libraries are pinned to a major version, so the project builds
  the same way on every machine.
