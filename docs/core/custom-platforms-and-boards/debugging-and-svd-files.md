---
description: "Add debug tools, debug servers and SVD register files to a PlatformIO development platform."
---

# Debugging and SVD files

With the debug settings in your platform, a project needs no debug configuration
of its own: PlatformIO knows which debug server to start and where the register
names of the chip are. This page is for platform and board authors. It adds
debugging through an ST-LINK probe to the platform from
[Create a platform](./creating-platform.md) and describes the settings.

A platform provides four things for debugging:

| What | Where |
| --- | --- |
| The debugger, GDB. It is usually part of the toolchain. | `GDB` in `builder/main.py` |
| The debug server, such as OpenOCD, that connects GDB to the chip | A package in `platform.json` |
| The debug tools of a board: the probes and simulators that work with it | `debug.tools` in the board file |
| The SVD file, which names the peripheral registers of the chip | `debug.svd_path` in the board file and `misc/svd/` |

## Example: debug through ST-LINK {#example}

You need the `acme-platform` and `blink` folders from
[Build a small platform](./creating-platform.md#build-a-small-platform) and
[Add the upload](./creating-platform.md#add-the-upload). The upload already uses
OpenOCD, so its package is in `platform.json`.

1. In `acme-platform/builder/main.py`, add GDB to the first `env.Replace` call,
   below `CXX`. The Arm toolchain package contains it:

   ```python
   GDB="arm-none-eabi-gdb",
   ```

2. Add `debug` to `acme-platform/boards/acme-one.json`, next to `build` and
   `upload`:

   ```json
   "debug": {
     "svd_path": "stm32f103c8.svd",
     "tools": {
       "stlink": {
         "server": {
           "package": "tool-openocd",
           "executable": "bin/openocd",
           "arguments": [
             "-s", "$PACKAGE_DIR/openocd/scripts",
             "-f", "interface/stlink.cfg",
             "-c", "transport select swd",
             "-f", "target/stm32f1x.cfg"
           ]
         }
       }
     }
   }
   ```

3. Create `acme-platform/misc/svd/stm32f103c8.svd`. This short file describes
   one register, the output of port C that drives the LED. For your chip, use the
   complete file from its vendor:

   ```xml
   <device schemaVersion="1.1">
     <name>STM32F103C8</name>
     <version>1.0</version>
     <description>One register of the STM32F103C8</description>
     <addressUnitBits>8</addressUnitBits>
     <width>32</width>
     <peripherals>
       <peripheral>
         <name>GPIOC</name>
         <baseAddress>0x40011000</baseAddress>
         <addressBlock>
           <offset>0x0</offset>
           <size>0x400</size>
           <usage>registers</usage>
         </addressBlock>
         <registers>
           <register>
             <name>ODR</name>
             <description>Port output data register</description>
             <addressOffset>0xC</addressOffset>
             <size>32</size>
             <fields>
               <field>
                 <name>ODR13</name>
                 <bitOffset>13</bitOffset>
                 <bitWidth>1</bitWidth>
               </field>
             </fields>
           </register>
         </registers>
       </peripheral>
     </peripherals>
   </device>
   ```

4. Check what PlatformIO found. Run this command in the `blink` folder:

   ```bash
   pio project metadata --environment acme-one
   ```

   `gdb_path` and `svd_path` in the output are full paths, shortened here:

   ```text
   gdb_path        =  ".../packages/toolchain-gccarmnoneeabi/bin/arm-none-eabi-gdb"
   svd_path        =  ".../acme-platform/misc/svd/stm32f103c8.svd"
   ```

   If `svd_path` is `null`, PlatformIO did not find the file. It prints no other
   message.

5. Connect the board through the probe and start a debug session:

   ```bash
   pio debug --environment acme-one --interface=gdb -x .pioinit
   ```

   PlatformIO Core builds the firmware in debug mode, then starts GDB and
   OpenOCD:

   ```text
   DEBUG: Current (stlink) External (stlink)
   ...
   Building in debug mode
   ...
   PlatformIO: debug_tool = stlink
   PlatformIO: Initializing remote target...
   xPack Open On-Chip Debugger 0.12.0+dev-02228-ge5888bda3-dirty (2025-10-04-22:59)
   ```

   If no probe is connected, the session ends with this error:

   ```text
   Error: open failed

   .pioinit:13: Error in sourced command file:
   Remote connection closed
   ```

PlatformIO IDE uses the same settings when you
[start debugging](../../debugging/quick-start.md) in Visual Studio Code, and
shows the registers from the SVD file.

## Debug tools {#debug-tools}

Each entry of `debug.tools` is one debug tool. Its name is the value that a
project can set in
[`debug_tool`](../../reference/platformio-ini/env/debug-tool.md). All fields are
optional:

| Field | Purpose |
| --- | --- |
| `server` | The [debug server](#debug-server) to start |
| `default` | `true` for the tool to use when the project does not select one |
| `onboard` | `true` for a probe that is part of the board |
| `port` | The address or serial port that GDB connects to |
| `speed` | The speed of the debug adapter. [`platform.py`](#platform-py) must pass it to the server. |
| `init_cmds` | GDB commands that replace the default start of the session |
| `extra_cmds` | GDB commands to run after `init_cmds` |
| `load_cmds`, `load_mode` | How and when to load the firmware |
| `init_break` | Where the session stops first |

The matching [`debug_*` options](../../debugging/configuration.md) of a project
take priority. `extra_cmds` is the exception: the commands of the project run
first, then those of the tool.

### Which tool is used {#tool-selection}

If a project does not set `debug_tool`, PlatformIO Core selects the tool in this
order:

1. A tool with `default`
2. A tool with `onboard`
3. Any other tool

If several tools match, the first one in alphabetical order is used.

### Tool names with built-in commands {#tool-names}

The tool name also selects the GDB commands that start the session. PlatformIO
Core has its own commands and port settings for these names: `blackmagic`,
`jlink`, `mspdebug`, `qemu` and `renode`. For any other name, it uses commands
for OpenOCD. If your server is not OpenOCD, set `init_cmds`, and set `port` if
the server does not listen on port 3333.

## Debug servers {#debug-server}

| Field of `server` | Purpose |
| --- | --- |
| `package` | The name of a package in `platform.json`. PlatformIO Core installs it when a debug session needs it. |
| `executable` | The path to the program in that package |
| `arguments` | The list of arguments. `$PACKAGE_DIR` is the folder of the package. |
| `ready_pattern` | Text in the output of the server that shows that it is ready. Without it, PlatformIO Core waits until the output stops. |
| `system` | The systems that the entry is for, such as `["windows_amd64"]`. Use it when `server` is a list with one entry per system. |

:::warning

At least one package in `platform.json` must have the type `uploader`. Without
one, PlatformIO Core treats the firmware as a program for your computer and does
not start the debug server. If your platform has no separate upload tool, give
the debug server package the type `uploader`.

:::

## Adjust the session in platform.py {#platform-py}

Use `platform.py` when the settings do not fit in a fixed JSON file:

- [`configure_debug_session`](./setup-logic.md#configure-debug-session) changes
  one session before the server starts. The example there passes the debug speed
  to OpenOCD.
- [`get_boards`](./setup-logic.md#get-boards) adds debug tools to many boards.
  [ST STM32](https://github.com/platformio/platform-ststm32/blob/develop/platform.py)
  creates its ST-LINK, J-Link, CMSIS-DAP and Black Magic tools this way, from
  short settings in the board files.

## SVD files {#svd-files}

An SVD file is an XML description of the peripheral registers of a chip. Chip
vendors publish these files. Check the license before you add one to a platform
that you share.

PlatformIO looks for the file in this order:

1. [`debug_svd_path`](../../reference/platformio-ini/env/debug-svd-path.md) in
   `platformio.ini`. The file must exist.
2. `debug.svd_path` of the board, as a path. A relative path starts in the
   project folder.
3. `debug.svd_path` of the board, in `misc/svd/` of the platform.
