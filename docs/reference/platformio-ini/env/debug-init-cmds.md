---
description: "The GDB commands that connect to the target device and set up a debug session, replacing those of the debug tool (platformio.ini option debug_init_cmds)."
---

# `debug_init_cmds`

- **Type:** String
- **Multiple values:** Yes

Initial commands that will be passed to back-end debugger.

PlatformIO dynamically configures back-end debugger depending on a debug environment. Here is [a list with default initial commands](https://github.com/platformio/platformio-core/tree/develop/platformio/debug/config) for the popular [Tools & Debug Probes](../../../debugging/probes/index.md).

For example, the custom initial commands for GDB:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_init_cmds =
  target extended-remote $DEBUG_PORT
  $INIT_BREAK
  monitor reset halt
  $LOAD_CMDS
  monitor init
  monitor reset halt
```
