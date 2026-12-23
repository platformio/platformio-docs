---
description: "The severities of defects that pio check reports: low, medium, high (platformio.ini option check_severity)."
---

# `check_severity`

- **Type:** String: `low`, `medium`, `high`
- **Multiple values:** Yes
- **Default:** `low`, `medium`, `high`

This option allows specifying the [Defect severity](../../../static-analysis/severity.md) types which will be reported by the [Check tools](../../../static-analysis/tools/index.md).

Another option for filtering source files is [`pio check --severity`](../../cli/pio-check.md#cmdoption-pio-check-severity) command.

## Example

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
check_severity = medium, high
```
