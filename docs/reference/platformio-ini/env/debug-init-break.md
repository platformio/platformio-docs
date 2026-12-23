---
description: "The breakpoint at which a debug session stops first, tbreak main by default (platformio.ini option debug_init_break)."
---

# `debug_init_break`

- **Type:** String
- **Multiple values:** No
- **Default:** `tbreak main`

An initial breakpoint that makes your program stop whenever a certain point in the program is reached. **Default** value is set to `tbreak main` and means creating a temporary breakpoint at `int main(...)` function and automatically delete it after the first time a program stops there.

- [GDB Setting Breakpoints](https://sourceware.org/gdb/onlinedocs/gdb/Set-Breaks.html#Set-Breaks)
- [GDB Breakpoint Locations](https://sourceware.org/gdb/onlinedocs/gdb/Specify-Location.html#Specify-Location)

:::note

Note that each debugging tool (adapter, probe) has limited number of hardware breakpoints.

If you need more **Project Initial Breakpoints**, place them in [debug_extra_cmds](./debug-extra-cmds.md).

:::

## Examples

Stop once at the first call of `loop()` of an Arduino sketch:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = arduino
debug_init_break = tbreak loop
```

Other values:

- `debug_init_break =` (empty): no initial breakpoint; the program runs until
  you pause it or it hits a breakpoint of yours.
- `debug_init_break = break main.cpp:13`: stop at line 13 of `main.cpp`, each
  time the program gets there.
- `debug_init_break = tbreak Reset_Handler`: stop once at the reset handler,
  before the startup code and `main()`.
