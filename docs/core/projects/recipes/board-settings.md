---
description: Change settings of a board definition in platformio.ini, or define your own board for a custom PCB.
---

# Change board settings

A [board definition](../../../reference/platformio-ini/env/board.md) gives
PlatformIO the MCU, its clock, the flash and RAM sizes and the upload
settings. When your hardware differs, change the setting in `platformio.ini`
instead of editing the platform's files, which an update would overwrite.

## Change one setting

Any option that starts with `board_` sets the value of the same name in the
board definition: `board_build.f_cpu` sets `build.f_cpu`, `board_upload.maximum_size`
sets `upload.maximum_size`. See the values a board has with
`pio boards --json-output <board_id>`, or in the platform's `boards/` folder.

An Arduino Uno clone with an 8 MHz crystal, programmed over ISP without a
bootloader, so the whole flash is free:

```ini
[env:uno_8mhz]
platform = atmelavr
board = uno
framework = arduino
board_build.f_cpu = 8000000L
board_upload.maximum_size = 32768
upload_protocol = usbasp
```

`board_build.f_cpu` changes what the code is compiled for (`F_CPU`, delays,
serial baud rates); it doesn't change the clock of the chip, which the crystal
and fuses set. `board_upload.maximum_size` is the limit that
`Checking size` compares the firmware with.

An ESP32 with a partition table that leaves more room for the application:

```ini
[env:esp32dev]
platform = espressif32
board = esp32dev
framework = arduino
board_build.partitions = huge_app.csv
```

A name like `huge_app.csv` refers to the tables that come with the Arduino
core for ESP32; any other value is a path to your own CSV file in the
project. The platform reads the application size from the table, so
`board_upload.maximum_size` is not needed here.

## Define your own board

For a custom PCB, write a board definition and keep it in the project's
[`boards_dir`](../../../reference/platformio-ini/platformio/boards-dir.md)
(`boards/` by default). Start from the definition of the closest existing
board: copy it from the platform's `boards/` folder and change what differs.
The file name is the board ID.

`boards/sensor_node.json`, an ATmega328P at 8 MHz:

```json
{
  "build": {
    "core": "arduino",
    "extra_flags": "-DARDUINO_AVR_PRO",
    "f_cpu": "8000000L",
    "mcu": "atmega328p",
    "variant": "eightanaloginputs"
  },
  "frameworks": ["arduino"],
  "name": "Sensor node rev. B",
  "upload": {
    "maximum_ram_size": 2048,
    "maximum_size": 30720,
    "protocol": "arduino",
    "require_upload_port": true,
    "speed": 57600
  },
  "url": "https://example.com/sensor-node",
  "vendor": "Example"
}
```

```ini
[env:sensor_node]
platform = atmelavr
board = sensor_node
framework = arduino
```

The board goes with the project in Git, so everyone builds for the same
hardware. More on the format: [Create a board](../../custom-platforms-and-boards/creating-board.md).
