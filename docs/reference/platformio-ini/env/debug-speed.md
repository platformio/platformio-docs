---
description: "The clock speed of the JTAG or SWD interface of the debug probe (platformio.ini option debug_speed)."
---

# `debug_speed`

- **Type:** String
- **Multiple values:** No

The debug adapter speed. The value format depends on the type of [Tools & Debug Probes](../../../debugging/probes/index.md).

:::note

Note that this option takes effect only if [Development Platforms](../../../hardware/platforms/index.md) implement it.

:::

## Examples

A fixed speed of 500 kHz, for a long or noisy SWD cable:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_speed = 500
```

J-Link also takes `debug_speed = auto` (the fastest speed that works) and
`debug_speed = adaptive` (adaptive clocking, for targets that support it).
