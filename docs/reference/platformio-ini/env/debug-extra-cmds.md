---
description: "GDB commands that run after the debug session is set up, besides the commands of the debug tool (platformio.ini option debug_extra_cmds)."
---

# `debug_extra_cmds`

- **Type:** String
- **Multiple values:** Yes

Extra commands that will be passed to back-end debugger after [debug_init_cmds](./debug-init-cmds.md). For example, add custom breakpoint and load `.gdbinit` from a project directory for GDB:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_extra_cmds =
  break main.c:42
  break stm32f4xx_it.c:100
  source .gdbinit
```

:::note

**Initial Project Breakpoints**: Use `break path/to/file:LINE_NUMBER` to define initial breakpoints for debug environment. Multiple breakpoints are allowed.

To save session breakpoints, use `save breakpoints [filename]` command in Debug Console. For example, `save breakpoints .gdbinit`. Later, this file could be loaded via `source [filename]` command. See above.

:::
