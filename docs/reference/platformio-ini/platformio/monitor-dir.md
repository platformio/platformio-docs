---
description: "The project folder with custom filters for the serial monitor (platformio.ini option monitor_dir)."
---

# `monitor_dir`

- **Type:** Path
- **Multiple values:** No
- **Default:** `${PROJECT_DIR}/monitor`
- **Environment variable:** [`PLATFORMIO_MONITOR_DIR`](../../environment-variables.md#envvar-PLATFORMIO_MONITOR_DIR), overrides the value in `platformio.ini`

The folder of the project with
[custom filters](../../cli/pio-device/monitor.md#custom-filters) for
[`pio device monitor`](../../cli/pio-device/monitor.md): Python files whose
names start with `filter_`. The monitor loads them when it starts, and
[`monitor_filters`](../env/monitor-filters.md) turns them on by their `NAME`.

## Example

```text
project/
├── platformio.ini
├── src/
└── tools/
    └── monitor/
        └── filter_drop_nul.py
```

```ini
[platformio]
monitor_dir = tools/monitor

[env:uno]
platform = atmelavr
board = uno
framework = arduino
monitor_speed = 115200
monitor_filters = drop_nul
```

`tools/monitor/filter_drop_nul.py` removes the NUL characters that the device
sends:

```python
from platformio.public import DeviceMonitorFilterBase


class DropNul(DeviceMonitorFilterBase):
    NAME = "drop_nul"

    def rx(self, text):
        return text.replace("\x00", "")
```
