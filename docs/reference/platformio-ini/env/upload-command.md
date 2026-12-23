---
description: "A custom upload command that replaces the one of the development platform (platformio.ini option upload_command)."
---

# `upload_command`

- **Type:** String
- **Multiple values:** No

Replaces the upload command of the
[development platform](../../../hardware/platforms/index.md) with your own.
It takes effect only with `upload_protocol = custom`. Write the whole command
here, or put its options in [`upload_flags`](./upload-flags.md) and refer to
them as `$UPLOAD_FLAGS`.

A development platform declares its upload commands in its `builder/main.py`;
see the [open-source development platforms](https://github.com/topics/platformio-platform)
on GitHub.

The command runs through the shell of your operating system, after PlatformIO
replaces these variables:

| Variable | Value |
| --- | --- |
| `$SOURCE` | The firmware file to upload, usually `firmware.bin`, `firmware.hex` or `firmware.elf`, depending on the platform |
| `$UPLOAD_PORT` | The value of [`upload_port`](./upload-port.md), or the port that PlatformIO detected |
| `$UPLOAD_FLAGS` | The values of [`upload_flags`](./upload-flags.md) |
| `$UPLOADERFLAGS` | The options that the platform prepared for its own upload tool |
| `$PROJECT_DIR`, `$BUILD_DIR` | The project folder and the build folder of the environment |

Run `pio run -t envdump` to see every variable and its value.

## Examples

Upload through an Arduino board that runs the ArduinoISP sketch:

```ini
[env:program_via_arduinoisp]
platform = atmelavr
framework = arduino
board = uno
upload_port = /dev/ttyUSB0
upload_protocol = custom
upload_flags =
    -C
    ${platformio.packages_dir}/tool-avrdude/avrdude.conf
    -p
    atmega328p
    -P
    $UPLOAD_PORT
    -b
    19200
    -c
    stk500v1
upload_command = avrdude $UPLOAD_FLAGS -U flash:w:$SOURCE:i
```

Upload with a USBasp programmer, which needs no port:

```ini
[env:program_via_usbasp]
platform = atmelavr
framework = arduino
board = uno
upload_protocol = custom
upload_flags =
    -C
    ${platformio.packages_dir}/tool-avrdude/avrdude.conf
    -p
    atmega328p
    -P
    usb
    -c
    usbasp
upload_command = avrdude $UPLOAD_FLAGS -U flash:w:$SOURCE:i
```

Upload an STM32 firmware with `st-flash` from the
[stlink tools](https://github.com/stlink-org/stlink). `$SOURCE` is
`firmware.bin` here, so the command gives the flash start address:

```ini
[env:upload_with_st_flash]
platform = ststm32
framework = stm32cube
board = bluepill_f103c8
platform_packages = platformio/tool-stlink
upload_protocol = custom
upload_command = ${platformio.packages_dir}/tool-stlink/bin/st-flash --reset write $SOURCE 0x8000000
```

For an upload over the network, see
[Upload firmware over HTTP](../../../core/scripting/examples/upload-over-http.md).

:::tip

On the [Atmel AVR platform](../../../hardware/platforms/atmelavr.mdx) you
often need no custom command: `upload_protocol` takes any avrdude programmer
ID, such as `upload_protocol = usbasp`, and passes it to avrdude as `-c`. Use
`upload_command` when you need options the platform doesn't pass.

:::
