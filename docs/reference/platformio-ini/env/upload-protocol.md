---
description: "The tool or interface that uploads the firmware to the board, such as a debug probe, a serial bootloader or USB DFU (platformio.ini option upload_protocol)."
---

# `upload_protocol`

- **Type:** String
- **Multiple values:** No
- **Default:** the board's `upload.protocol`

How the firmware gets to the target device: through a debug probe (`stlink`,
`jlink`, `cmsis-dap`, `blackmagic` and others), a serial bootloader
(`serial`, `esptool`, `arduino`), USB DFU (`dfu`), a mass-storage drive
(`mbed`) or the network (`espota`). The development platform picks the
upload tool and its arguments from this value.

On some boards, `renode` runs the firmware in the Renode simulator instead, and
[`pio test`](../../../unit-testing/simulators/renode.md) runs unit tests in it.

Each board definition lists the protocols it supports and the default one.
See them on the page of the board in [Boards](/hardware/boards), or with
`pio boards --json-output <board_id>`, under `upload.protocols` and
`upload.protocol`. [`pio run -t upload`](../../cli/pio-run.md) prints them
too:

```text
AVAILABLE: blackmagic, cmsis-dap, jlink, mbed, stlink
CURRENT: upload_protocol = stlink
```

For a protocol that it doesn't know, most development platforms print
`Warning! Unknown upload protocol` and uploads nothing.
`upload_protocol = custom` runs your own
[`upload_command`](./upload-command.md) instead.

## Example

A Nucleo board whose on-board ST-Link was reflashed with the J-Link firmware
of SEGGER:

```ini
[env:nucleo_f401re]
platform = ststm32
board = nucleo_f401re
framework = stm32cube
upload_protocol = jlink
```

## See also

- [`upload_port`](./upload-port.md)
- [`upload_flags`](./upload-flags.md)
- [`debug_tool`](./debug-tool.md), the probe for debugging, which is set
  apart from the upload protocol
