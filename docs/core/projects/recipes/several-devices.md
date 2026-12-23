---
description: Upload, monitor and test several boards connected to one computer, each on its own serial port.
---

# Several devices on one computer

With one board connected, PlatformIO finds its port by itself. With several,
it may pick the wrong one, and port names such as `/dev/ttyUSB0` change with
the order you plug them in. Give each environment the port of its board, by a
name that stays the same.

## Find stable port names

```bash
pio device list
```

Each port is listed with its USB IDs and, for most USB-to-serial chips, a
serial number (`SER=`). Names that contain the serial number stay the same
across reconnects:

| OS | Stable name |
| --- | --- |
| Linux | `/dev/serial/by-id/usb-<vendor>_<product>_<serial>-if00-port0` |
| macOS | `/dev/cu.usbserial-<serial>` for FTDI and CP210x chips, `/dev/cu.usbmodem<number>` for native USB |
| Windows | `COM<n>`: Windows keeps the number for a device with a serial number; change it in Device Manager |

:::note

Some boards come with the same serial number, such as `0001` on many CP210x
chips, and can't be told apart by it. On Linux, use the name by USB socket
instead, `/dev/serial/by-path/...`, and keep each board in its socket.

:::

## One environment per device

[`upload_port`](../../../reference/platformio-ini/env/upload-port.md),
[`monitor_port`](../../../reference/platformio-ini/env/monitor-port.md) and
[`test_port`](../../../reference/platformio-ini/env/test-port.md) accept
the wildcards `*`, `?` and `[...]`, so a part of the name is enough:

```ini
[env]
platform = espressif32
board = esp32dev
framework = arduino

[env:gateway]
upload_port = /dev/serial/by-id/*A50285BI*
monitor_port = /dev/serial/by-id/*A50285BI*
test_port = /dev/serial/by-id/*A50285BI*

[env:sensor]
upload_port = /dev/serial/by-id/*0001AF34*
monitor_port = /dev/serial/by-id/*0001AF34*
test_port = /dev/serial/by-id/*0001AF34*
```

```bash
pio run -e gateway -e sensor -t upload
pio device monitor -e sensor
pio test -e gateway
```

Ports depend on the machine, so on a team put them in a
[local settings file](./local-settings.md) rather than in `platformio.ini`.

## One environment, several devices

To flash the same firmware to boards one after another, keep one environment
and pass the port on the command line:

```bash
pio run -e sensor -t upload --upload-port "/dev/serial/by-id/*0001AF34*"
pio run -e sensor -t upload --upload-port "/dev/serial/by-id/*0001AF35*"
```

Quote a pattern, so that the shell passes it to PlatformIO unchanged. The
second command compiles nothing again; it only uploads.
