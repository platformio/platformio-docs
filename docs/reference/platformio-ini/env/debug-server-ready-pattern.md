---
description: "A pattern in the output of the debug server that tells PlatformIO the server is ready for GDB (platformio.ini option debug_server_ready_pattern)."
---

# `debug_server_ready_pattern`

- **Type:** String
- **Multiple values:** No

Text in the output of the [debug server](./debug-server.md) that tells
PlatformIO that the server is ready, so that it starts GDB. PlatformIO looks
for the pattern in what the server has written so far to its standard output
and standard error. Without a pattern, PlatformIO starts GDB when the server
has written nothing for half a second.

A pattern is plain text that can occur anywhere in the output. A pattern that
starts with `^` is a
[Python regular expression](https://docs.python.org/3/library/re.html) that
must match from the start of the output; begin it with `^[\s\S]*` to match a
line anywhere in the output.

## Examples

Plain text, for the J-Link GDB server:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_tool = jlink
debug_server_ready_pattern = Waiting for GDB connection
```

A regular expression, for OpenOCD on any port:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_tool = stlink
debug_server_ready_pattern = ^[\s\S]*Listening on port \d+ for gdb connections
```
