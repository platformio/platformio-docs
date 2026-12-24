---
description: "Describe your own board in a JSON file: chip, memory, upload and debug settings for PlatformIO."
---

# Create a board

A board file is a JSON file that describes the hardware of one board: the chip,
its memory, and how to upload and debug the firmware. This page is for engineers
whose board uses a chip that a [development platform](../../hardware/platforms/index.md)
already supports. If no platform supports the chip,
[create a platform](./creating-platform.md) first.

PlatformIO already has files for many boards. Look for yours in the
[Boards](../../hardware/boards/index.md) catalog or with
[`pio boards`](../../reference/cli/pio-boards.md). To change only one or two
settings of an existing board, you do not need a file: see
[Change board settings](../projects/recipes/board-settings.md).

## Example: a board with an STM32G431 {#example}

The [WeAct Studio STM32G431 CoreBoard](https://github.com/WeActStudio/WeActStudio.STM32G431CoreBoard)
is a small board with an STM32G431CBU6. The ST STM32 platform 20.1.0 supports the
chip, but has no file for this board.

You need [PlatformIO Core](../install/index.md) and an empty folder. The result
is this project:

```text
blink/
  boards/weact_g431cbu6.json
  platformio.ini
  src/main.cpp
```

1. Create `boards/weact_g431cbu6.json`. The file name without `.json` is the
   board ID:

   ```json
   {
     "name": "WeAct Studio STM32G431 CoreBoard",
     "vendor": "WeAct Studio",
     "url": "https://github.com/WeActStudio/WeActStudio.STM32G431CoreBoard",
     "platforms": ["ststm32"],
     "frameworks": ["arduino"],
     "build": {
       "mcu": "stm32g431cbu6",
       "cpu": "cortex-m4",
       "f_cpu": "170000000L",
       "product_line": "STM32G431xx",
       "extra_flags": "-DSTM32G4 -DSTM32G4xx -DSTM32G431xx",
       "core": "stm32",
       "variant": "STM32G4xx/G431C(6-8-B)U_G441CBU",
       "arduino": {
         "board": "GENERIC_G431CBUX"
       }
     },
     "upload": {
       "maximum_ram_size": 32768,
       "maximum_size": 131072,
       "protocol": "stlink",
       "protocols": ["stlink", "cmsis-dap", "jlink"]
     },
     "debug": {
       "default_tools": ["stlink"],
       "jlink_device": "STM32G431CB",
       "openocd_target": "stm32g4x",
       "svd_path": "STM32G431xx.svd"
     }
   }
   ```

   Most values come from `genericSTM32G431CB.json`, a board of the platform with
   the same chip. The name, the vendor and the URL are those of the new board.

2. Create `platformio.ini`:

   ```ini
   [env:weact_g431cbu6]
   platform = ststm32@~20.1.0
   board = weact_g431cbu6
   framework = arduino
   ```

3. Create `src/main.cpp`. The program toggles the blue LED on pin PC6:

   ```cpp
   #include <Arduino.h>

   void setup()
   {
       pinMode(PC6, OUTPUT);
   }

   void loop()
   {
       digitalWrite(PC6, !digitalRead(PC6));
       delay(500);
   }
   ```

4. Build the project:

   ```bash
   pio run
   ```

   The first build also installs the platform and its packages. Check that the
   name, the memory sizes and the debug tools are those of your board:

   ```text
   PLATFORM: ST STM32 (20.1.0) > WeAct Studio STM32G431 CoreBoard
   HARDWARE: STM32G431CBU6 170MHz, 32KB RAM, 128KB Flash
   DEBUG: Current (stlink) External (cmsis-dap, jlink, stlink)
   ...
   RAM:   [          ]   2.8% (used 928 bytes from 32768 bytes)
   Flash: [=         ]   9.5% (used 12496 bytes from 131072 bytes)
   Building .pio/build/weact_g431cbu6/firmware.bin
   ========================= [SUCCESS] Took 13.48 seconds =========================
   ```

5. Find the board in the list of boards. Run this command in the project folder:

   ```bash
   pio boards weact_g431
   ```

   ```text
   Platform: ststm32
   ================================================================================
   ID              MCU            Frequency    Flash    RAM    Name
   --------------  -------------  -----------  -------  -----  --------------------------------
   weact_g431cbu6  STM32G431CBU6  170MHz       128KB    32KB   WeAct Studio STM32G431 CoreBoard
   ```

   `pio boards` shows your board only after its platform is installed.

6. Connect an ST-LINK probe to the SWD pins of the board and upload the
   firmware:

   ```bash
   pio run --target upload
   ```

   ```text
   AVAILABLE: cmsis-dap, jlink, stlink
   CURRENT: upload_protocol = stlink
   Uploading .pio/build/weact_g431cbu6/firmware.elf
   ```

   If no probe is connected, OpenOCD stops with this error:

   ```text
   Error: open failed
   ** OpenOCD init failed **
   ```

<a id="installation"></a>

## Choose where to keep the file {#board-lookup}

PlatformIO Core looks for the board ID in this order and uses the first file it
finds:

| Order | Folder | Use it for |
| --- | --- | --- |
| 1 | [`boards_dir`](../../reference/platformio-ini/platformio/boards-dir.md) of the project, `boards/` by default | One project. The file is in Git with the code. |
| 2 | `boards/` in [`core_dir`](../../reference/platformio-ini/platformio/core-dir.md) | All projects on your computer |
| 3 | `boards/` of the platform | Everyone who uses [your platform](./creating-platform.md#boards) |

A file in your project replaces a board of the platform with the same ID. Use a
new ID if you want to keep both.

## Fields of a board file {#json-structure}

`name`, `url` and `vendor` are required. Without one of them, PlatformIO Core
stops with this error:

```text
UserSideException: Please specify name, url and vendor fields for .../boards/weact_g431cbu6.json
```

| Field | Purpose |
| --- | --- |
| `name` | The name of the board |
| `vendor` | The company that makes the board |
| `url` | The web page of the board |
| `platforms` | The names of the platforms that can use the file. Without it, every platform can. |
| `frameworks` | The frameworks that work on the board. A project that sets [`framework`](../../reference/platformio-ini/env/framework.md) can use only these. |
| [`build`](#build) | The chip and the compiler settings |
| [`upload`](#upload) | The memory sizes and the upload settings |
| [`debug`](#debug) | The debug tools and the SVD file |

PlatformIO Core reads some fields of `build`, `upload` and `debug` itself. The
platform and the framework read the others, so their names differ between
platforms. To see what your platform uses, copy the file of a board with the
same chip or chip family. The files are in the `boards` folder of each
[platform on GitHub](https://github.com/topics/platformio-platform), and in
`platforms/<platform>/boards/` in `core_dir` after you install a platform.

### Build settings {#build}

PlatformIO Core reads these fields:

| Field of `build` | Purpose |
| --- | --- |
| `mcu` | The chip |
| `f_cpu` | The clock frequency in hertz, such as `"170000000L"` |
| `ldscript` | The linker script |
| `hwids` | The USB vendor and product IDs of the board, such as `[["0x2341", "0x0043"]]`. PlatformIO Core uses them to find its serial port. |

The other fields in the example belong to the ST STM32 platform and its Arduino
core. `variant` is the folder with the pin definitions of the chip.
`arduino.board` is the name of the board in the Arduino core. Without it, the
core takes the name from the board ID, and the build stops with this error:

```text
fatal error: variant_WEACT_G431CBU6.h: No such file or directory
```

### Upload settings {#upload}

PlatformIO Core reads these fields:

| Field of `upload` | Purpose |
| --- | --- |
| `maximum_size` | The flash size for the program in bytes, without the space for a bootloader. A larger program fails the build. |
| `maximum_ram_size` | The RAM size in bytes. If the static data is larger, you get a warning. |
| `protocol` | The default upload protocol. The platform defines the names. |
| `protocols` | All protocols that work with the board. Many platforms print the list during an upload. |
| `speed` | The default speed of a serial upload |

A project can select another protocol or speed with
[`upload_protocol`](../../reference/platformio-ini/env/upload-protocol.md) and
[`upload_speed`](../../reference/platformio-ini/env/upload-speed.md).

Platforms have more fields. For example, `offset_address` is the start address of
the program in flash, and `require_upload_port` tells the platform that the
upload needs a serial port.

### Debug settings {#debug}

There are two ways to add debug tools. Which one you need depends on the platform:

- **Short settings.** Many platforms create the debug tools in Python. In the
  example, ST STM32 creates one tool for each probe in `upload.protocols`. It
  passes `openocd_target` to OpenOCD and `jlink_device` to the J-Link server.
  `default_tools` lists the tools to use when a project does not select one, and
  `onboard_tools` lists the probes that are part of the board.
- **Complete tools.** `debug.tools` describes each tool with its debug server.
  PlatformIO Core reads it on every platform. Use it when the platform has no
  short settings, or for a probe that the platform does not know. For the fields
  and an example, see
  [Debugging and SVD files](./debugging-and-svd-files.md#debug-tools).

`svd_path` names the file with the peripheral registers of the chip. It is a file
in `misc/svd/` of the platform, as in the example, or a path in your project.

To check the settings, run this command in the project folder:

```bash
pio project metadata --environment weact_g431cbu6
```

`svd_path` in the output is the full path, shortened here. It is `null` if
PlatformIO did not find the file:

```text
svd_path        =  ".../platforms/ststm32/misc/svd/STM32G431xx.svd"
```

Then [start debugging](../../debugging/quick-start.md) in Visual Studio Code, or
use [`pio debug`](../../reference/cli/pio-debug.md).

## If PlatformIO does not find the board {#unknown-board}

```text
UnknownBoard: Unknown board ID 'weact_g431cbu6'
```

Check these points:

- The value of `board` is the file name without `.json`.
- The file is in one of the [three folders](#board-lookup).
- `platforms` contains the name of the platform that the project uses. If it
  does not, PlatformIO Core ignores the file and does not look in the next
  folder.

<a id="examples"></a>

## Share the board {#share}

To add your board to PlatformIO for everyone, open a pull request with the file
in the repository of the platform, such as
[ST STM32](https://github.com/platformio/platform-ststm32).
