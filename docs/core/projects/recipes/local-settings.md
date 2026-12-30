---
description: Keep each developer's upload port, Wi-Fi credentials and other local settings in a file that stays out of Git.
---

# Local settings out of Git

Some settings belong to one machine, not to the project: the serial port your
board is on, your Wi-Fi password, a faster upload speed that works with your
cable. Put them in a second configuration file that Git ignores, and let
`platformio.ini` read it with
[`extra_configs`](../../../reference/platformio-ini/platformio/extra-configs.md).

## 1. Read the local file

`platformio.ini`, committed:

```ini
[platformio]
extra_configs = platformio_override.ini

[env:esp32dev]
platform = espressif32 @ ^9.0.0
board = esp32dev
framework = arduino
build_flags =
    '-D WIFI_SSID="${wifi.ssid}"'
    '-D WIFI_PASS="${wifi.password}"'

[wifi]
ssid =
password =
```

A missing `platformio_override.ini` is not an error, so the project builds
for everyone; the empty `[wifi]` values are the defaults.

## 2. Keep it out of Git

`.gitignore`:

```text
platformio_override.ini
```

## 3. Each developer writes their own

`platformio_override.ini`, not committed:

```ini
[env:esp32dev]
upload_port = /dev/cu.usbserial-0001
monitor_port = /dev/cu.usbserial-0001
upload_speed = 921600

[wifi]
ssid = my network
password = my password
```

Options in the extra file are added to the sections of `platformio.ini`; an
option set in both files takes the value of the extra file. Run
`pio project config` to see the result.

:::tip

Commit a `platformio_override.ini.example` with the options a developer is
expected to set, so a new team member knows what to copy.

:::

## In CI

CI has no override file, so the build uses the defaults. To pass secrets
there, use environment variables instead; see
[Keep secrets out of `platformio.ini`](../../../reference/platformio-ini/interpolation.md#keep-secrets-out).
