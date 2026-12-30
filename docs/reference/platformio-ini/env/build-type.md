---
description: "The build configuration of an environment: release, debug or test (platformio.ini option build_type)."
---

# `build_type`

- **Type:** String: `release`, `test`, `debug`
- **Multiple values:** No
- **Default:** `release`

The [build configuration](../../../core/projects/build-configurations.md) of
the environment. You rarely set it: [`pio debug`](../../cli/pio-debug.md)
builds in `debug` and [`pio test`](../../cli/pio-test.md) in `test` by
themselves. Set it for an environment that should always build with debug
information, such as one you flash and then attach a debugger to.

## Example

A release and a debug environment for the same board, so that switching
between them doesn't rebuild the project each time:

```ini
[env]
platform = ststm32
board = nucleo_f401re
framework = stm32cube

[env:release]

[env:debug]
build_type = debug
```

The flags of the debug configuration come from
[`debug_build_flags`](./debug-build-flags.md).
