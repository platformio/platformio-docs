---
description: "The static analysis tools that pio check runs: cppcheck, clangtidy (platformio.ini option check_tool)."
---

# `check_tool`

- **Type:** String: `cppcheck`, `clangtidy`
- **Multiple values:** Yes
- **Default:** `cppcheck`

A name of the check tool used for analysis. This option is useful when you want to check source code with two or more tools.

See available tools in [Check tools](../../../static-analysis/tools/index.md).

## Example

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
check_tool = cppcheck, clangtidy
```
