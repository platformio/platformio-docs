---
description: "The baud rate at which the unit test runner reads test results from the target device (platformio.ini option test_speed)."
---

# `test_speed`

- **Type:** Integer
- **Multiple values:** No
- **Default:** `115200`

The [baud rate](https://en.wikipedia.org/wiki/Baud) at which
[`pio test`](../../cli/pio-test.md) reads the output of the tests from
[`test_port`](./test-port.md).

With the [Unity](../../../unit-testing/frameworks/unity.md) test framework on
the Arduino or Mbed framework, PlatformIO also opens the serial port of the
test firmware at this rate, with `Serial.begin()` or `pc.baud()`. With other
frameworks, such as ESP-IDF or Zephyr, the framework or your code sets the
rate of the console, so set `test_speed` to that rate.

## Example

A slow board, or a long cable, that loses characters at 115200:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
test_speed = 9600
```
