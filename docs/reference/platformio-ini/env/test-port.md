---
description: "The serial port on which the unit test runner reads test results from the target device (platformio.ini option test_port)."
---

# `test_port`

- **Type:** String
- **Multiple values:** No

The serial port on which [`pio test`](../../cli/pio-test.md) reads the output
of the tests from the target device. It takes the same values as
[`monitor_port`](./monitor-port.md): a device name such as `/dev/ttyUSB0` or
`COM3`, a pattern such as `/dev/cu.usbserial*`, or a URL that
[pySerial](https://pyserial.readthedocs.io/en/latest/url_handlers.html)
supports, such as `socket://192.168.1.50:23`. The `--test-port` option of
`pio test` overrides it.

Without `test_port`, PlatformIO looks for the port of the board, the same way
as for [`upload_port`](./upload-port.md). Set it when more than one device is
connected, or when the test output comes on another port than the upload
does, such as a USB-to-serial adapter on a UART pin. List the ports with
[`pio device list`](../../cli/pio-device/list.md).

The output is read at [`test_speed`](./test-speed.md).

## Example

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
upload_port = /dev/ttyACM0
test_port = /dev/ttyACM0
```
