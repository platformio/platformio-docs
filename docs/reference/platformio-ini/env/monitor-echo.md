---
description: "Show the characters that you type in the serial monitor, for a device that doesn't echo them (platformio.ini option monitor_echo)."
---

# `monitor_echo`

- **Type:** Boolean: `yes` or `no`
- **Multiple values:** No
- **Default:** `no`

Whether [`pio device monitor`](../../cli/pio-device/monitor.md) prints the
characters that you type, besides sending them to the device. Most firmware
doesn't echo what it receives, so without local echo you type blind. Turn it
on for a firmware that reads commands from the serial port and doesn't echo
them; leave it off when the device echoes, or each character shows twice.
The `--echo` option of the monitor turns it on for one session.

## Example

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
monitor_speed = 115200
monitor_echo = yes
```

With the default [`monitor_eol`](./monitor-eol.md), Enter sends `\r\n` to the
device.
