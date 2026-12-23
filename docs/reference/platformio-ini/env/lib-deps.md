---
description: "A list of project library dependencies which should be installed automatically before a build process (platformio.ini option lib_deps)."
---

# `lib_deps`

- **Type:** String
- **Multiple values:** Yes
- **Deprecated name:** `lib_use`, `lib_force`, `lib_install` (still accepted, with a warning)

:::info[See also]

Read [Dependency Management](../../../core/libraries/dependencies.md) guide first.

:::

Specify project dependencies using [Package Specifications](../../cli/pio-pkg/install.md#cmd-pkg-install-specifications) that should be installed automatically to the [libdeps_dir](../platformio/libdeps-dir.md) before environment processing.

If you have multiple build environments that depend on the same libraries, you can use [Section \[env\]](./index.md) or [Interpolation of Values](../interpolation.md) to use the common configuration.

Check the [PlatformIO Registry](https://registry.piolabs.com) for the available libraries and the installation instructions.

## Example

```ini
[env:myenv]
lib_deps =
  ; name-based (built-in library in framework)
  SPI

  ; owner-based declaration
  knolleary/PubSubClient

  ; version requirement: any 7.x from 7.4.3 on
  bblanchon/ArduinoJson @ ^7.4.3

  ; Git repository at a tag
  https://github.com/knolleary/pubsubclient.git#v2.8

  ; archive of a tag, installed under a custom name
  IRremote=https://github.com/crankyoldgit/IRremoteESP8266/archive/refs/tags/v2.9.0.zip
```
