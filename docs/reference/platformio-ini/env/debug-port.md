---
description: "The address that GDB connects to: the port of a debug server or the serial port of a debug probe (platformio.ini option debug_port)."
---

# `debug_port`

- **Type:** String
- **Multiple values:** No
- **Default:** set by the [debug tool](./debug-tool.md)

The remote target that GDB connects to with `target extended-remote` (or
`target remote`): the `host:port` of a GDB server, or the serial port of a
probe that has the GDB server built in, such as the
[Black Magic Probe](../../../debugging/probes/blackmagic.md).

Without `debug_port`, the debug tool gives the address: `:3333` for OpenOCD
based tools, `:2331` for J-Link, `:2000` for `mspdebug` and `:1234` for QEMU.
OpenOCD with no `debug_port` talks to GDB over a pipe instead of a TCP port.
For the Black Magic Probe, PlatformIO looks for the serial port of the probe.

Set `debug_port` when:

- the GDB server runs on another machine, or listens on another port. Set
  [`debug_server`](./debug-server.md) to an empty value, so that PlatformIO
  doesn't start a local server;
- PlatformIO picks the wrong serial port for a Black Magic Probe, for
  example when more than one is connected. For this probe, the value can also
  be a pattern with `*`, `?` and `[...]`; PlatformIO takes the first serial
  port that matches.

## Examples

A Black Magic Probe on Linux; its GDB server is the first of its two serial
ports:

```ini
[env:bluepill_f103c8]
platform = ststm32
board = bluepill_f103c8
framework = arduino
debug_tool = blackmagic
debug_port = /dev/ttyACM0
```

On macOS the port is `/dev/cu.usbmodem<serial>1`, on Windows `COM<n>`; list
the ports with [`pio device list`](../../cli/pio-device/list.md).

An OpenOCD server that already runs on another machine at `192.168.1.20`,
for an ST-Link probe connected to it:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_tool = stlink
debug_server =
debug_port = 192.168.1.20:3333
```

OpenOCD listens only on `localhost` by default; start it on that machine with
`-c "bindto 0.0.0.0"` to accept the connection.

## See also

- [`debug_server`](./debug-server.md)
- [`debug_tool`](./debug-tool.md)
