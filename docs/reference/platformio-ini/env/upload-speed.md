---
description: "The baud rate of a serial upload to a board's bootloader (platformio.ini option upload_speed)."
---

# `upload_speed`

- **Type:** Integer
- **Multiple values:** No
- **Default:** the board's `upload.speed`

The [baud rate](https://en.wikipedia.org/wiki/Baud) of the serial connection
when the upload tool talks to a bootloader on the board, as `esptool` does on
ESP32 and ESP8266, `avrdude` with the Arduino bootloader, or `stm32flash`
with `upload_protocol = serial` on STM32.

Uploads through a debug probe (`stlink`, `jlink`, `cmsis-dap` and others),
over USB DFU or over the network don't use a serial baud rate and ignore this
option. Their speed, where they have one, is set in
[`upload_flags`](./upload-flags.md) or by [`debug_speed`](./debug-speed.md).

Without `upload_speed`, the board definition gives the rate, such as 460800
for `esp32dev` and 115200 for `uno`. See it with
`pio boards --json-output <board_id>`, under `upload.speed`.

:::note

`upload_speed` is only for uploading. The speed of your firmware's serial
output, for the serial monitor, is [`monitor_speed`](./monitor-speed.md).

:::

## Example

A long or poor USB cable makes a fast ESP32 upload fail with errors such as
`A fatal error occurred: ... Timed out` or `Invalid head of packet`. Lower the
rate:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
upload_speed = 115200
```

The other way round, ESP32 boards with a good USB-to-serial chip often upload
at `921600`, twice as fast as the default. The rate must be one that the
bootloader of the board supports: the Arduino bootloader of an `uno`, for
example, works only at 115200.
