---
description: Reuse values across platformio.ini with ${section.option}, built-in variables and system environment variables.
---

# Interpolation of values

A value in `platformio.ini` can include other values with `${...}`: options
from any section, built-in variables, and system environment variables. Use it
to avoid repeating settings and to keep secrets out of the file.

## Syntax {#syntax}

| Syntax | Inserts | Example |
| --- | --- | --- |
| `${<section>.<option>}` | The value of an option in another section | `${extra.lib_deps}`: the `lib_deps` option of the `[extra]` section |
| `${env.<option>}` | The value of an option in the shared [`[env]`](./env/index.md#common-env) section | `${env.build_flags}` |
| `${platformio.<option>}` | The value of an option in the [`[platformio]`](./platformio/index.md) section | `${platformio.packages_dir}`: the [`packages_dir`](./platformio/packages-dir.md) path |
| `${this.<option>}` | The value of another option in the current section | `${this.board}` |
| `${this.__env__}` | The name of the current environment (only in `[env:NAME]` sections) | `foo` in `[env:foo]` |
| `${sysenv.<name>}` | A system environment variable | `${sysenv.HOME}`: the home directory on macOS and Linux |
| `${PROJECT_DIR}` | The project directory | |
| `${PROJECT_HASH}` | The project folder name and a short hash of its path | `myproject-8f66e9463d` |
| `${UNIX_TIME}` | The current [Unix time](https://en.wikipedia.org/wiki/Unix_time) | `1699999999` |

Any other `${NAME}` is passed unchanged to the build system as an
[SCons construction variable](../scripting-api/construction-environments.md),
for example `${BUILD_DIR}`.

Rules:

- Interpolation works only in values, not in option or section names.
- A value can contain several references, and referenced values can contain
  references themselves. Circular references are reported as an error.
- `[platformio]` and `[env]` are reserved names. For your own shared values,
  use another section name, such as `[extra]` or `[common]`.

:::tip

To share options between environments, the shared [`[env]`](./env/index.md#common-env)
section and the [`extends`](./env/extends.md)
option are often simpler than interpolation.

:::

## Example {#example}

```ini
; COMMON options
; Each "[env:***]" extends this "[env]" by default
[env]
framework = arduino
build_flags = -D VERSION=1.2.3

; CUSTOM options
; You need manually inject these options into a section
; using ${extra.<name_of_option>} (see below)
[extra]
lib_deps_builtin =
  SPI
  Wire
lib_deps_external =
  bblanchon/ArduinoJson @ ^7.4.3

[env:uno]
platform = atmelavr
board = uno
lib_deps =
  ${extra.lib_deps_builtin}
  ${extra.lib_deps_external}
platform_packages =
  platformio/tool-simavr
test_speed = 9600
test_testing_command =
  ${platformio.packages_dir}/tool-simavr/bin/simavr
  -m
  atmega328p
  -f
  16000000L
  ${platformio.build_dir}/${this.__env__}/firmware.elf

[env:esp32dev]
platform = platformio/espressif32
board = esp32dev
build_flags =
  ${env.build_flags}
  -Wall
lib_deps =
  ${extra.lib_deps_builtin}
  ${extra.lib_deps_external}
  knolleary/PubSubClient @ ^2.8
  paulstoffregen/OneWire @ ^2.3.8
```

## Keep secrets out of `platformio.ini` {#keep-secrets-out}

Read passwords, keys and other values that must not go into Git from system
environment variables with `${sysenv.NAME}`. To pass one to your code as a C
string, quote the whole flag in single quotes and the value in double quotes;
PlatformIO escapes the double quotes for the compiler:

```ini
[env:esp32dev]
platform = platformio/espressif32
board = esp32dev
framework = arduino
build_flags =
  '-D WIFI_SSID="${sysenv.WIFI_SSID}"'
  '-D WIFI_PASS="${sysenv.WIFI_PASS}"'
```

```cpp
WiFi.begin(WIFI_SSID, WIFI_PASS);
```

Set the variables in the shell that runs PlatformIO, as plain values: no extra
quotes or escaping, also for values with spaces.

```bash
# macOS and Linux
export WIFI_SSID='my ssid name'
export WIFI_PASS='my password'
```

```bat
:: Windows, Command Prompt: everything after "=" is the value, quotes included
set WIFI_SSID=my ssid name
set WIFI_PASS=my password
```

```powershell
# Windows, PowerShell
$env:WIFI_SSID = 'my ssid name'
$env:WIFI_PASS = 'my password'
```

An unset variable gives an empty string, so the firmware builds without the
value. For values that each developer sets once, a
[local configuration file](./platformio/extra-configs.md) that stays out of Git
is an alternative to environment variables.

:::warning

A value with a quote (`"` or `'`) breaks the build, and a dollar sign (`$`)
or a backslash (`\`) silently changes it: `a$b` reaches the firmware as `a`.
Keep such secrets out of `build_flags`: read them in an
[extra script](../../core/scripting/index.md) and write them to a generated
header instead.

:::
