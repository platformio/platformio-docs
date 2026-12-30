---
description: "The GDB server that PlatformIO starts for a debug session, as an executable and its arguments, or none (platformio.ini option debug_server)."
---

# `debug_server`

- **Type:** String
- **Multiple values:** Yes

The GDB server that PlatformIO starts for a debug session, such as OpenOCD or
the J-Link GDB server. The [debug tool](./debug-tool.md) of the board brings
its own server; set `debug_server` to start another one, or to change its
arguments, for example for a [custom debug probe](../../../debugging/probes/custom.md).

The first line of the value is the executable of the server, each next line
one argument. An empty value starts no server.

## Examples

OpenOCD with the configuration of the Nucleo board. With `debug_tool = custom`
PlatformIO doesn't install the server for you, so
[`platform_packages`](./platform-packages.md) adds the OpenOCD package of the
platform:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
platform_packages = platformio/tool-openocd@~3.1200.7
debug_tool = custom
debug_server =
  ${platformio.packages_dir}/tool-openocd/bin/openocd
  -s
  ${platformio.packages_dir}/tool-openocd/openocd/scripts
  -f
  board/st_nucleo_f4.cfg
```

An empty value starts no server, for a GDB server that already runs; set
[`debug_port`](./debug-port.md) to its address:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_tool = stlink
debug_server =
debug_port = localhost:3333
```
