---
description: "The serial port monitor and the serial plotter in PlatformIO IDE."
---

# Serial monitor and plotter

Plot data from the device and monitor its serial port in PlatformIO IDE.

## Serial & UDP plotter {#serial-udp-plotter}

See [Teleplot - Ridiculously-simple telemetry viewer](https://marketplace.visualstudio.com/items?itemName=alexnesnes.teleplot) community extension.

<a id="ide-vscode-serial-port-monitor"></a>

## Serial port monitor {#serial-port-monitor}

You can customize Serial Port Monitor using [Monitor options](../reference/platformio-ini/env/monitor-options.md) in [`platformio.ini`](../reference/platformio-ini/index.md):

- [monitor_port](../reference/platformio-ini/env/monitor-port.md)
- [monitor_speed](../reference/platformio-ini/env/monitor-speed.md)
- [monitor_parity](../reference/platformio-ini/env/monitor-parity.md)
- [monitor_filters](../reference/platformio-ini/env/monitor-filters.md)
- [monitor_rts](../reference/platformio-ini/env/monitor-rts.md)
- [monitor_dtr](../reference/platformio-ini/env/monitor-dtr.md)
- [monitor_eol](../reference/platformio-ini/env/monitor-eol.md)
- [monitor_raw](../reference/platformio-ini/env/monitor-raw.md)
- [monitor_echo](../reference/platformio-ini/env/monitor-echo.md)

Example:

```ini
[env:esp32dev]
platform = platformio/espressif32
framework = arduino
board = esp32dev

; Custom Serial Monitor port
monitor_port = /dev/ttyUSB1

; Custom Serial Monitor speed (baud rate)
monitor_speed = 115200
```
