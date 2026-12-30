---
description: "Add packages to an environment or replace the toolchain, framework or tools of its development platform (platformio.ini option platform_packages)."
---

# `platform_packages`

- **Type:** String
- **Multiple values:** Yes

Packages to install for this environment, in addition to the ones the
[development platform](../../../hardware/platforms/index.md) brings. A package
with the same name as one of the platform's packages replaces it: use this to
pin a toolchain, to try a framework from its Git repository, or to add a tool.
Write each package as a
[package specification](../../cli/pio-pkg/install.md#cmd-pkg-install-specifications).

The name must be the one the platform uses: a package with a different name is
installed next to the platform's own package, which the build still uses. Run
`pio pkg list -e <env>` to see the packages of an environment and their names.

Find toolchains, frameworks and tools in the
[PlatformIO Registry](https://registry.piolabs.com).

## Examples

```ini
[env:pinned_toolchain]
platform = atmelavr
board = uno
framework = arduino
platform_packages =
  ; pin AVR GCC 7.3 instead of the platform's default
  platformio/toolchain-atmelavr @ ~3.70300.0

[env:framework_from_git]
platform = espressif8266
board = nodemcuv2
framework = arduino
platform_packages =
  ; Arduino core for ESP8266 from its Git repository, at a tag
  framework-arduinoespressif8266 @ https://github.com/esp8266/Arduino.git#3.1.2

[env:extra_tool]
platform = ststm32
board = nucleo_f401re
platform_packages =
  ; OpenOCD from the PlatformIO Registry, also for upload_protocol = custom
  platformio/tool-openocd @ ^3.1200.0
```

:::warning

A package from a Git branch, or with no version requirement, changes under
you: the next clean install can bring a different toolchain or framework. Pin a
version, tag or commit. See
[Version requirements](../../cli/pio-pkg/install.md#cmd-pkg-install-requirements).

:::
