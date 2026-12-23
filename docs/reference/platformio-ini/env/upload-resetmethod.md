---
description: "How esptool resets an ESP8266 into its bootloader before an upload, and starts the firmware after it (platformio.ini option upload_resetmethod)."
---

# `upload_resetmethod`

- **Type:** String
- **Multiple values:** No
- **Default:** the board's `upload.resetmethod`

How the upload tool resets the target device before and after a serial
upload. Only the [Espressif 8266](/hardware/platforms/espressif8266)
development platform uses it; it maps the value to the `--before` and
`--after` options of `esptool`:

| Value | `--before` | `--after` | For boards |
| --- | --- | --- | --- |
| `nodemcu` | `default_reset` | `hard_reset` | with an auto-reset circuit on DTR and RTS, such as `nodemcuv2` and `d1_mini` |
| `ck` | `no_reset` | `soft_reset` | without one, such as `esp01` and `esp07` |
| any other value | `no_reset_no_sync` | `soft_reset` | that you put into the bootloader yourself |

With `ck`, or any other value, hold `GPIO0` low while you reset the module, so
that it starts in its bootloader, then upload.

## Example

An ESP-07 module, whose board definition defaults to `ck`, on a
USB-to-serial adapter that connects DTR and RTS to `GPIO0` and `RST` the same
way as a NodeMCU board:

```ini
[env:esp07]
platform = espressif8266
board = esp07
framework = arduino
upload_resetmethod = nodemcu
```
