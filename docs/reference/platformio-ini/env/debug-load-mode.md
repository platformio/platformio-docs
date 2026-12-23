---
description: "When a debug session loads the firmware into the target device: always, only when it changed, or never (platformio.ini option debug_load_mode)."
---

# `debug_load_mode`

- **Type:** String: `always`, `modified`, `manual`
- **Multiple values:** No
- **Default:** `always`

When [`pio debug`](../../cli/pio-debug.md) and the debugger of PlatformIO IDE
load the firmware into the target device at the start of a debug session:

- `always`: load it at every start of a session.
- `modified`: load it only when the firmware file differs from the one loaded
  last time. PlatformIO keeps a SHA-1 checksum of the loaded file next to it
  in the build folder. A session with unchanged code starts faster and spares
  the flash memory a write cycle.
- `manual`: don't load it. The debugger attaches to the code that already
  runs on the target device, so flash the debug build yourself first, for
  example with `pio run -e <env> -t upload` and
  [`build_type = debug`](./build-type.md).

The load runs the [`debug_load_cmds`](./debug-load-cmds.md). The
`--load-mode` option of [`pio debug`](../../cli/pio-debug.md) overrides this
option for one session.

## Example

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_load_mode = modified
```

## See also

- [`debug_load_cmds`](./debug-load-cmds.md)
- [`debug_tool`](./debug-tool.md)
