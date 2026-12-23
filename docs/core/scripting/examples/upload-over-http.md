---
description: Upload firmware over HTTP to a device that runs an update server, with upload_protocol = custom and curl.
---

# Upload firmware over HTTP (OTA)

When a device runs an HTTP update server, `pio run -t upload` can send the
firmware to it instead of using a serial port. This example uses the
`ESP8266HTTPUpdateServer` library of the Arduino core for ESP8266, which
accepts a firmware file at `http://<device>/update`. The same approach works
for any device or server that takes a file in an HTTP `POST`.

For the built-in OTA protocol of the Arduino cores for ESP8266 and ESP32
(`upload_protocol = espota`), see
[Over-the-Air (OTA) update](/hardware/platforms/espressif8266#platform-espressif-ota).

## Set up the device

Flash a firmware that starts the update server over a serial port once:

```cpp
#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>
#include <ESP8266HTTPUpdateServer.h>

ESP8266WebServer server(80);
ESP8266HTTPUpdateServer updater;

void setup() {
  WiFi.begin(WIFI_SSID, WIFI_PASS);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
  }
  updater.setup(&server, "/update", "admin", OTA_PASSWORD);
  server.begin();
}

void loop() {
  server.handleClient();
}
```

## Configure the upload

`upload_protocol = custom` replaces the upload step with
[`upload_command`](../../../reference/platformio-ini/env/upload-command.md).
`$SOURCE` is the firmware file, `firmware.bin`, and `$UPLOAD_PORT` is the
device address from [`upload_port`](../../../reference/platformio-ini/env/upload-port.md):

```ini
[env:nodemcuv2_ota]
platform = espressif8266
board = nodemcuv2
framework = arduino
build_flags =
  '-D WIFI_SSID="${sysenv.WIFI_SSID}"'
  '-D WIFI_PASS="${sysenv.WIFI_PASS}"'
  '-D OTA_PASSWORD="${sysenv.OTA_PASSWORD}"'
upload_protocol = custom
upload_port = 192.168.1.20
upload_command = curl --fail --user admin:${sysenv.OTA_PASSWORD} -F "firmware=@$SOURCE" http://$UPLOAD_PORT/update
```

The passwords come from environment variables, so they stay out of
`platformio.ini` (see
[Interpolation of values](../../../reference/platformio-ini/interpolation.md#keep-secrets-out)).
`curl` ships with macOS, Windows 10 and later, and most Linux distributions.

## Upload

```bash
pio run -e nodemcuv2_ota -t upload
```

The device writes the new firmware, answers `Update Success!` and restarts.
With `--fail`, a wrong user name or password (HTTP 401) fails the upload. A
firmware the device can't write still gets HTTP 200, with `Update error:` and
the reason in the answer, so read the output.

:::warning

Plain HTTP sends the password and the firmware unencrypted. Use this only on a
network you trust.

:::

To send the firmware to another device, override the address for one run:

```bash
pio run -e nodemcuv2_ota -t upload --upload-port 192.168.1.21
```
