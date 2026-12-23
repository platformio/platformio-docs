---
description: "The debug probe or tool of an environment, such as stlink, jlink or cmsis-dap (platformio.ini option debug_tool)."
---

# `debug_tool`

- **Type:** String
- **Multiple values:** No

A name of debugging tool. This option is useful when board supports more than one debugging tool (adapter, probe) or you want to create [Custom](../../../debugging/probes/custom.md) debugging configuration.

See available tools in [Tools & Debug Probes](../../../debugging/probes/index.md).

## Example

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
debug_tool = jlink
```
