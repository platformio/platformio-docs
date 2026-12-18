---
title: "ThingPulse ePulse Feather C6"
custom_edit_url: "https://github.com/platformio/platformio-docs/tree/develop/scripts/docspregen"
description: "ThingPulse ePulse Feather C6 (ESP32C6, 160MHz, 4MB flash, 320KB RAM): PlatformIO board ID, configuration, uploading and debugging."
displayed_sidebar: "hardware"
---

# ThingPulse ePulse Feather C6

## Hardware

Platform [Espressif 32](../../platforms/espressif32.mdx): ESP32 is a series of low-cost, low-power system on a chip microcontrollers with integrated Wi-Fi and Bluetooth. ESP32 integrates an antenna switch, RF balun, power amplifier, low-noise receive amplifier, filters, and power management modules.

| Specification | Value |
|---|---|
| **Microcontroller** | ESP32C6 |
| **Frequency** | 160MHz |
| **Flash** | 4MB |
| **RAM** | 320KB |
| **Vendor** | [ThingPulse](https://thingpulse.com/product/epulse-feather-low-power-esp32-c6/?utm_source=docs.piolabs.com&utm_medium=docs) |

## Configuration

Use the board ID `thingpulse_epulse_feather_c6` in the [board](../../../reference/platformio-ini/env/board.md) option of [platformio.ini](../../../reference/platformio-ini/index.md):

```ini
[env:thingpulse_epulse_feather_c6]
platform = espressif32
board = thingpulse_epulse_feather_c6
```

To override a setting of the board manifest [thingpulse_epulse_feather_c6.json](https://github.com/platformio/platform-espressif32/blob/master/boards/thingpulse_epulse_feather_c6.json) in a project environment, use an option named `board_` followed by the setting's JSON path, for example `board_build.mcu` or `board_build.f_cpu`:

```ini
[env:thingpulse_epulse_feather_c6]
platform = espressif32
board = thingpulse_epulse_feather_c6

; change microcontroller
board_build.mcu = esp32c6

; change MCU frequency
board_build.f_cpu = 160000000L
```

## Uploading

ThingPulse ePulse Feather C6 supports these upload protocols:

- `cmsis-dap`
- `esp-bridge`
- `esp-builtin`
- `esp-prog`
- `espota`
- `esptool`
- `iot-bus-jtag`
- `jlink`
- `minimodule`
- `olimex-arm-usb-ocd`
- `olimex-arm-usb-ocd-h`
- `olimex-arm-usb-tiny-h`
- `olimex-jtag-tiny`
- `tumpa`

The default is `esptool`.

To use another one, set the [upload_protocol](../../../reference/platformio-ini/env/upload-protocol.md) option:

```ini
[env:thingpulse_epulse_feather_c6]
platform = espressif32
board = thingpulse_epulse_feather_c6

upload_protocol = esptool
```

## Debugging

The ThingPulse ePulse Feather C6 has no on-board debug probe: [Debugging](../../../debugging/index.md) needs one of the external probes below.

Select the probe with the [debug_tool](../../../reference/platformio-ini/env/debug-tool.md) option in [platformio.ini](../../../reference/platformio-ini/index.md). If you do not set it, the probe marked as default is used.

:::warning

Most debug probes need a driver or udev rules. See the probe's page for instructions.

:::

| Compatible probes | On-board | Default |
|---|---|---|
| [CMSIS-DAP](../../../debugging/probes/cmsis-dap.md) |  | Yes |
| `esp-bridge` |  |  |
| `esp-builtin` |  |  |
| [ESP-Prog](../../../debugging/probes/esp-prog.md) |  |  |
| [oddWires IOT-Bus JTAG](../../../debugging/probes/iot-bus-jtag.md) |  |  |
| [J-LINK](../../../debugging/probes/jlink.md) |  |  |
| [Mini-Module FT2232H](../../../debugging/probes/minimodule.md) |  |  |
| [Olimex ARM-USB-OCD](../../../debugging/probes/olimex-arm-usb-ocd.md) |  |  |
| [Olimex ARM-USB-OCD-H](../../../debugging/probes/olimex-arm-usb-ocd-h.md) |  |  |
| [Olimex ARM-USB-TINY-H](../../../debugging/probes/olimex-arm-usb-tiny-h.md) |  |  |
| [Olimex ARM-USB-TINY](../../../debugging/probes/olimex-jtag-tiny.md) |  |  |
| [TIAO USB Multi-Protocol adapter (TUMPA)](../../../debugging/probes/tumpa.md) |  |  |

## Frameworks

| Name | Description |
|---|---|
| [Arduino](../../frameworks/arduino.mdx) | Arduino Wiring-based Framework allows writing cross-platform software to control devices attached to a wide range of Arduino boards to create all kinds of creative coding, interactive objects, spaces or physical experiences. |
| [Espressif IoT Development Framework](../../frameworks/espidf.mdx) | Espressif IoT Development Framework. Official development framework for ESP32 chip |
