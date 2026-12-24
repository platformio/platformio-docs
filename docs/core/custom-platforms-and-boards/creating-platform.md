---
description: "Add your own chip, toolchain or SDK to PlatformIO as a development platform."
---

# Create a platform

A development platform is one package that tells PlatformIO how to build
firmware for a family of chips. It names the toolchain, the boards, the build
steps and the debug tools. This page describes the parts of a platform and
builds a small one step by step.

A project installs the whole platform with one line in `platformio.ini`:

```ini
[env:acme-one]
platform = https://github.com/acme/acme-platform.git#v1.0.0
board = acme-one
```

Everyone who builds the project gets the platform from that line: you, your
team, a CI job or an AI agent.

:::note

You may not need a platform. If an existing one supports your microcontroller,
[create a board](./creating-board.md) instead.

:::

<a id="examples"></a>

## The six parts of a platform {#platform-parts}

A platform is a folder. Only `platform.json` and `builder/main.py` are required
for a build.

| Part | What it holds | Files |
| --- | --- | --- |
| [Toolchains and SDKs](#packages) | Compilers, frameworks and tools, each with a version | `platform.json` |
| [Boards](#boards) | Chip, memory, upload and debug settings | `boards/` |
| [Build and upload](#build-script-main-py) | The build and upload steps, in Python | `builder/` |
| [Setup logic](#setup-logic) | Code that picks the packages for each board and framework | `platform.py` |
| [Debugging](#debugging) | Debug tools, debug servers and SVD register files | `platform.py`, `boards/`, `misc/svd/` |
| [Knowledge](#knowledge) | Notes, datasheets and examples | `docs/`, `examples/` |

For complete platforms, see the
[platforms on GitHub](https://github.com/topics/platformio-platform).
[ST STM32](https://github.com/platformio/platform-ststm32) uses all the parts
except `docs/`.

<a id="platform-creating-packages"></a>
<a id="platform-creating-manifest-file"></a>
<a id="manifest-file-platform-json"></a>

### Toolchains and SDKs {#packages}

`platform.json` is the manifest of the platform. Its `packages` field lists the
compilers, frameworks and tools that the platform needs, each with a version
requirement. PlatformIO Core downloads them for the operating system of the
user.

| Field of a package | Purpose |
| --- | --- |
| `type` | `toolchain`, `framework`, `uploader` or `debugger`. PlatformIO Core adds toolchains, uploaders and debuggers to `PATH` during a build. |
| `owner` | The owner of the package in the [PlatformIO Registry](https://registry.piolabs.com) |
| `version` | A [version requirement](../../reference/cli/pio-pkg/install.md#cmd-pkg-install-requirements), or the URL of a Git repository or an archive |
| `optional` | `true` if the package is installed only when it is needed. A framework package is needed when a project uses the framework, an uploader when the project is uploaded. |

To find a package that already exists, use
[`pio pkg search`](../../reference/cli/pio-pkg/search.md). To publish your own
toolchain, use [`pio pkg publish`](../../reference/cli/pio-pkg/publish.md).

The `frameworks` field connects a framework name to its package and to the
script that builds it:

```json
"frameworks": {
  "acme-sdk": {
    "package": "framework-acme-sdk",
    "script": "builder/frameworks/acme-sdk.py"
  }
}
```

### Boards {#boards}

Each JSON file in `boards/` describes one board. The file name is the board ID:
`boards/acme-one.json` is `board = acme-one`. For the format, see
[Create a board](./creating-board.md).

<a id="platform-creating-build-script"></a>

### Build and upload {#build-script-main-py}

`builder/main.py` is the build script. It runs in
[SCons](https://scons.org), a build tool written in Python, and sets the
compiler, the flags and the steps from source code to a firmware file. It can
use everything in SCons: your own builders, extra steps and project targets.

### Setup logic {#setup-logic}

`platform.py` is optional. It holds Python code that runs before a build. Use
it when the choice of packages depends on the board, the framework or the
upload protocol.

The class name comes from the platform name. Remove everything except letters,
digits and `_`, write the rest in lower case with a first capital, and add
`Platform`. For `acme-platform` the class is `AcmeplatformPlatform`:

```python
from platformio.public import PlatformBase


class AcmeplatformPlatform(PlatformBase):
    pass
```

With any other name, `pio run` stops with
`module 'platformio.platform.acme-platform' has no attribute 'AcmeplatformPlatform'`.

For all methods and a tested example, see [Setup logic](./setup-logic.md).

### Debugging {#debugging}

The `debug` section of a board file lists the debug tools of the board and
names its SVD file, which describes the peripheral registers of the chip. SVD
files go into `misc/svd/`. A debug server, such as OpenOCD, is a package in
`platform.json`. `platform.py` can adjust a debug session before it starts.
For the settings and a tested example, see
[Debugging and SVD files](./debugging-and-svd-files.md).

### Knowledge {#knowledge}

Keep what you know about the hardware next to the code that uses it: notes on
pins, clocks and known errors in `docs/`, and complete projects in `examples/`.
Agents read short Markdown files more easily than PDF files.

When PlatformIO Core packs a platform, it leaves out `docs/` and all PDF files
unless `platform.json` has an `export` field. See
[files included in a package](../../reference/cli/pio-pkg/pack.md#files-included-in-package).

## Build a small platform {#build-a-small-platform}

In these steps you create `acme-platform` with one board and build a program
for it. The Acme One is an invented board with a real chip, the STM32F103C8.
PlatformIO already supports this chip, so its compiler is in the registry.

You need [PlatformIO Core](../install/index.md) and an empty folder. The result
is two folders next to each other:

```text
acme-platform/
  platform.json
  boards/acme-one.json
  builder/main.py
  ldscripts/stm32f103c8.ld
blink/
  platformio.ini
  src/main.c
```

1. Create `acme-platform/platform.json`. The platform needs one package, the
   Arm compiler:

   ```json
   {
     "name": "acme-platform",
     "title": "Acme Platform",
     "description": "Development platform for Acme boards",
     "version": "1.0.0",
     "license": "Apache-2.0",
     "engines": {
       "platformio": "^6"
     },
     "packages": {
       "toolchain-gccarmnoneeabi": {
         "type": "toolchain",
         "owner": "platformio",
         "version": "~1.120301.0"
       }
     }
   }
   ```

2. Create `acme-platform/boards/acme-one.json`:

   ```json
   {
     "name": "Acme One",
     "vendor": "Acme",
     "url": "https://example.com/acme-one",
     "build": {
       "mcu": "stm32f103c8t6",
       "cpu": "cortex-m3",
       "f_cpu": "8000000L",
       "ldscript": "stm32f103c8.ld"
     },
     "upload": {
       "maximum_ram_size": 20480,
       "maximum_size": 65536
     }
   }
   ```

3. Create `acme-platform/ldscripts/stm32f103c8.ld`, the linker script that the
   board file names. PlatformIO Core finds it because `ldscripts/` is in the
   library path of the linker:

   ```text
   ENTRY(Reset_Handler)

   MEMORY
   {
     FLASH (rx)  : ORIGIN = 0x08000000, LENGTH = 64K
     RAM   (rwx) : ORIGIN = 0x20000000, LENGTH = 20K
   }

   _estack = ORIGIN(RAM) + LENGTH(RAM);

   SECTIONS
   {
     .text :
     {
       KEEP(*(.isr_vector))
       *(.text*)
       *(.rodata*)
       . = ALIGN(4);
     } > FLASH

     .data :
     {
       _sdata = .;
       *(.data*)
       . = ALIGN(4);
       _edata = .;
     } > RAM AT > FLASH
     _sidata = LOADADDR(.data);

     .bss (NOLOAD) :
     {
       _sbss = .;
       *(.bss*)
       *(COMMON)
       . = ALIGN(4);
       _ebss = .;
     } > RAM
   }
   ```

4. Create `acme-platform/builder/main.py`. It sets the tools and the flags,
   builds `firmware.elf` and converts it to `firmware.bin`:

   ```python
   from os.path import join

   from SCons.Script import Builder, Default, DefaultEnvironment

   env = DefaultEnvironment()
   board = env.BoardConfig()

   env.Replace(
       AR="arm-none-eabi-gcc-ar",
       AS="arm-none-eabi-as",
       CC="arm-none-eabi-gcc",
       CXX="arm-none-eabi-g++",
       OBJCOPY="arm-none-eabi-objcopy",
       RANLIB="arm-none-eabi-gcc-ranlib",
       SIZETOOL="arm-none-eabi-size",
       PROGNAME="firmware",
       PROGSUFFIX=".elf",
   )

   cpu_flags = ["-mthumb", "-mcpu=%s" % board.get("build.cpu")]

   env.Append(
       ASFLAGS=cpu_flags,
       CCFLAGS=cpu_flags + ["-Os", "-Wall", "-ffunction-sections", "-fdata-sections"],
       LINKFLAGS=cpu_flags + ["-nostartfiles", "-Wl,--gc-sections"],
       BUILDERS={
           "ElfToBin": Builder(
               action=env.VerboseAction(
                   "$OBJCOPY -O binary $SOURCE $TARGET", "Building $TARGET"
               ),
               suffix=".bin",
           )
       },
   )

   target_elf = env.BuildProgram()
   target_bin = env.ElfToBin(join("$BUILD_DIR", "${PROGNAME}"), target_elf)

   Default(target_bin)
   ```

   `env.BuildProgram()` compiles the project and its libraries. The linker
   script comes from `build.ldscript` in the board file.

5. Create `blink/platformio.ini`. The `symlink://` prefix uses the platform
   folder in place, so every change in it applies to the next build:

   ```ini
   [env:acme-one]
   platform = symlink://../acme-platform
   board = acme-one
   ```

6. Create `blink/src/main.c`. The platform has no framework, so the program
   brings its own start-up code. The vector table holds only the two entries
   that the chip needs to start:

   ```c
   #include <stdint.h>

   #define RCC_APB2ENR (*(volatile uint32_t *)0x40021018)
   #define GPIOC_CRH   (*(volatile uint32_t *)0x40011004)
   #define GPIOC_ODR   (*(volatile uint32_t *)0x4001100C)

   extern uint32_t _estack, _sidata, _sdata, _edata, _sbss, _ebss;

   int main(void)
   {
       RCC_APB2ENR |= 1 << 4;                                // enable the port C clock
       GPIOC_CRH = (GPIOC_CRH & ~(0xF << 20)) | (0x2 << 20); // PC13 is an output

       while (1) {
           GPIOC_ODR ^= 1 << 13;
           for (volatile uint32_t i = 0; i < 200000; i++) {
           }
       }
   }

   void Reset_Handler(void)
   {
       uint32_t *src = &_sidata;

       for (uint32_t *dst = &_sdata; dst < &_edata;) {
           *dst++ = *src++;
       }
       for (uint32_t *dst = &_sbss; dst < &_ebss;) {
           *dst++ = 0;
       }
       main();
   }

   __attribute__((section(".isr_vector"), used))
   static const void *vectors[] = {&_estack, Reset_Handler};
   ```

7. Build the project in the `blink` folder:

   ```bash
   pio run
   ```

   The first build installs the platform and the compiler, and then builds the
   firmware:

   ```text
   Processing acme-one (platform: symlink://../acme-platform; board: acme-one)
   Platform Manager: Installing symlink://../acme-platform
   Platform Manager: acme-platform@1.0.0 has been installed!
   Tool Manager: Installing platformio/toolchain-gccarmnoneeabi @ ~1.120301.0
   Tool Manager: toolchain-gccarmnoneeabi@1.120301.0 has been installed!
   Tool Manager: Installing platformio/tool-scons @ ~4.41101.0
   Tool Manager: tool-scons@4.41101.0 has been installed!
   ...
   PLATFORM: Acme Platform (1.0.0) > Acme One
   HARDWARE: STM32F103C8T6 8MHz, 20KB RAM, 64KB Flash
   PACKAGES:
    - toolchain-gccarmnoneeabi @ 1.120301.0 (12.3.1)
   ...
   Building in release mode
   Compiling .pio/build/acme-one/src/main.o
   Linking .pio/build/acme-one/firmware.elf
   Checking size .pio/build/acme-one/firmware.elf
   Building .pio/build/acme-one/firmware.bin
   Advanced Memory Usage is available via "PlatformIO Home > Project Inspect"
   RAM:   [          ]   0.0% (used 0 bytes from 20480 bytes)
   Flash: [          ]   0.8% (used 556 bytes from 65536 bytes)
   ========================= [SUCCESS] Took 14.14 seconds =========================
   ```

The firmware is in `.pio/build/acme-one/firmware.bin`.

To check that PlatformIO finds the board, run `pio boards acme`:

```text
Platform: acme-platform
================================================================================
ID        MCU            Frequency    Flash    RAM    Name
--------  -------------  -----------  -------  -----  --------
acme-one  STM32F103C8T6  8MHz         64KB     20KB   Acme One
```

## Add the upload {#add-the-upload}

An upload needs a tool and a project target. This example uses OpenOCD with an
ST-LINK probe.

1. Add OpenOCD to `packages` in `platform.json`:

   ```json
   "tool-openocd": {
     "type": "uploader",
     "optional": true,
     "owner": "platformio",
     "version": "~3.1200.0"
   }
   ```

2. Add the target to `builder/main.py`, above `Default(target_bin)`:

   ```python
   env.Replace(
       UPLOADCMD="openocd -f interface/stlink.cfg -f target/stm32f1x.cfg"
       ' -c "program {$SOURCE} verify reset exit"'
   )
   env.AddPlatformTarget(
       "upload", target_elf, env.VerboseAction("$UPLOADCMD", "Uploading $SOURCE"), "Upload"
   )
   ```

3. Connect a board with an STM32F103C8 through the probe. On a Blue Pill board,
   the program blinks the LED on pin PC13. Upload the firmware:

   ```bash
   pio run --target upload
   ```

   The first upload installs OpenOCD. If no probe is connected, OpenOCD stops
   with this error:

   ```text
   Error: open failed
   ** OpenOCD init failed **
   ```

<a id="platform-creating-installation"></a>

## Use the platform in a project {#installation}

Set the [`platform`](../../reference/platformio-ini/env/platform.md) option to
the place where the platform is:

| Place | Value of `platform` |
| --- | --- |
| A folder on your computer | `symlink://../acme-platform` |
| A Git repository, with a tag | `https://github.com/acme/acme-platform.git#v1.0.0` |
| The PlatformIO Registry | `acme/acme-platform@~1.0.0` |

PlatformIO Core installs the platform with the next `pio run`. For all formats,
see [package specifications](../../reference/cli/pio-pkg/install.md#cmd-pkg-install-specifications).

## Publish the platform {#publishing}

To publish the platform in the PlatformIO Registry, run
[`pio pkg publish`](../../reference/cli/pio-pkg/publish.md) in its folder. For
each new release, increase `version` in `platform.json` and publish again. To
remove a release, use
[`pio pkg unpublish`](../../reference/cli/pio-pkg/unpublish.md).
