---
description: "Choose packages, complete boards and adjust debug sessions of a PlatformIO development platform with Python code in platform.py."
---

# Setup logic (platform.py)

`platform.py` is the Python file of a development platform that decides what
`platform.json` cannot: which packages a project needs, how the boards are
completed, and how a debug session starts. This page is for platform authors.
It adds the file to the platform from
[Create a platform](./creating-platform.md) and describes each method.

The file is optional. Without it, PlatformIO Core uses its own `PlatformBase`
class, which installs the packages from `platform.json` and reads the boards
from `boards/`.

## Name the class {#class-name}

`platform.py` stands next to `platform.json` and defines one class, a subclass
of `PlatformBase`. PlatformIO Core finds the class by its name, which comes from
`name` in `platform.json`:

1. Remove everything except letters, digits and `_`.
2. Write the rest in lower case with a first capital.
3. Add `Platform`.

| Platform name | Class name |
| --- | --- |
| `ststm32` | `Ststm32Platform` |
| `acme-platform` | `AcmeplatformPlatform` |
| `acme_arm` | `Acme_armPlatform` |

A mistake in this file stops every command that loads the platform:

| Error | Cause |
| --- | --- |
| `AttributeError: module 'platformio.platform.acme-platform' has no attribute 'AcmeplatformPlatform'` | The class has another name. |
| `AssertionError` in `platform/factory.py` | The class is not a subclass of `PlatformBase`. |
| `UnknownPlatform: Unknown development platform 'acme-platform'` | The platform is installed, but an `import` in `platform.py` failed. |

## Choose a method {#methods}

Define only the methods that your platform needs:

| Method | When it runs | Use it to |
| --- | --- | --- |
| [`configure_default_packages`](#configure-default-packages) | Before PlatformIO Core installs or uses the packages of a project environment | Select packages and their versions |
| [`get_boards`](#get-boards) | When PlatformIO Core reads one board or lists all of them | Complete the board definitions |
| [`configure_debug_session`](#configure-debug-session) | When a debug session starts | Adjust the debug server |
| [`get_test_command`](#get-test-command) | Before and after `pio test` builds a test suite | Run unit tests in a simulator |
| [`generate_sample_code`](#generate-sample-code) | When a project is created with sample code | Write the first source file |
| [`on_installed`, `on_uninstalled`](#on-installed) | After the platform is installed or removed | Do extra setup and cleanup |

One command can call the same method several times. For example, `pio run` calls
`configure_default_packages` before it installs the packages and again before
the build. Write methods that are fast and give the same result each time.

## Example: one upload tool per protocol {#example}

For an upload, `PlatformBase` installs every package of the type `uploader`. A
platform with two upload tools then downloads both, although a project uses one.
In this example, `platform.py` selects the tool by the upload protocol.

You need the `acme-platform` and `blink` folders from
[Build a small platform](./creating-platform.md#build-a-small-platform) and
[Add the upload](./creating-platform.md#add-the-upload). The chip on the board,
an STM32F103C8, can be programmed through an ST-LINK probe or through a serial
port.

1. Add the serial upload tool to `packages` in `acme-platform/platform.json`,
   next to `tool-openocd`:

   ```json
   "tool-stm32flash": {
     "type": "uploader",
     "optional": true,
     "owner": "platformio",
     "version": "~0.7.0"
   }
   ```

2. Replace `upload` in `acme-platform/boards/acme-one.json`. The board now lists
   its upload protocols, and `stlink` is the default:

   ```json
   "upload": {
     "maximum_ram_size": 20480,
     "maximum_size": 65536,
     "protocol": "stlink",
     "protocols": ["stlink", "serial"]
   }
   ```

3. In `acme-platform/builder/main.py`, replace the upload code above
   `Default(target_bin)`:

   ```python
   if env.subst("$UPLOAD_PROTOCOL") == "serial":
       upload_source = target_bin
       upload_actions = [
           env.VerboseAction(env.AutodetectUploadPort, "Looking for upload port..."),
           env.VerboseAction("$UPLOADCMD", "Uploading $SOURCE"),
       ]
       env.Replace(
           UPLOADCMD='stm32flash -w "$SOURCE" -v -g 0x08000000 "$UPLOAD_PORT"'
       )
   else:
       upload_source = target_elf
       upload_actions = [env.VerboseAction("$UPLOADCMD", "Uploading $SOURCE")]
       env.Replace(
           UPLOADCMD="openocd -f interface/stlink.cfg -f target/stm32f1x.cfg"
           ' -c "program {$SOURCE} verify reset exit"'
       )

   env.AddPlatformTarget("upload", upload_source, upload_actions, "Upload")
   ```

4. Create `acme-platform/platform.py`:

   ```python
   from platformio.public import PlatformBase

   UPLOAD_PACKAGES = {"stlink": "tool-openocd", "serial": "tool-stm32flash"}


   class AcmeplatformPlatform(PlatformBase):
       def configure_default_packages(self, options, targets):
           super().configure_default_packages(options, targets)

           board = self.board_config(options["board"])
           protocol = options.get("upload_protocol", board.get("upload.protocol"))
           for name, package in UPLOAD_PACKAGES.items():
               if name != protocol:
                   self.packages[package]["optional"] = True
   ```

   The call to `super()` marks both upload tools as required. The loop then makes
   the unused one optional again.

5. Replace `blink/platformio.ini`. The second environment uploads through a
   serial port. Set `upload_port` to the port of your USB-to-serial adapter:

   ```ini
   [env:acme-one]
   platform = symlink://../acme-platform
   board = acme-one

   [env:acme-one-serial]
   platform = symlink://../acme-platform
   board = acme-one
   upload_protocol = serial
   upload_port = /dev/ttyUSB0
   ```

6. Upload through the serial port. Run this command in the `blink` folder:

   ```bash
   pio run --environment acme-one-serial --target upload
   ```

   PlatformIO Core installs `tool-stm32flash` and does not install OpenOCD:

   ```text
   Processing acme-one-serial (platform: symlink://../acme-platform; board: acme-one)
   Tool Manager: Installing platformio/tool-stm32flash @ ~0.7.0
   Tool Manager: tool-stm32flash@0.7.0 has been installed!
   ...
   PACKAGES:
    - tool-stm32flash @ 0.7.0
    - toolchain-gccarmnoneeabi @ 1.120301.0 (12.3.1)
   ...
   Configuring upload protocol...
   AVAILABLE: serial, stlink
   CURRENT: upload_protocol = serial
   Looking for upload port...
   Using manually specified: /dev/ttyUSB0
   Uploading .pio/build/acme-one-serial/firmware.bin
   stm32flash 0.7
   ```

   If no adapter is connected to that port, `stm32flash` stops with this error:

   ```text
   Failed to open port: /dev/ttyUSB0
   ```

7. Upload through the ST-LINK probe:

   ```bash
   pio run --environment acme-one --target upload
   ```

   This time PlatformIO Core installs OpenOCD:

   ```text
   Tool Manager: Installing platformio/tool-openocd @ ~3.1200.0
   Tool Manager: tool-openocd@3.1200.7 has been installed!
   ...
   Configuring upload protocol...
   AVAILABLE: serial, stlink
   CURRENT: upload_protocol = stlink
   Uploading .pio/build/acme-one/firmware.elf
   ```

   If no probe is connected, OpenOCD stops with `Error: open failed`.

## Methods {#method-reference}

### `configure_default_packages(options, targets)` {#configure-default-packages}

Selects the packages for one project environment.

- `options` is a dictionary with the options of the environment in
  `platformio.ini`. Options that accept several values, such as `framework`, are
  lists.
- `targets` is the list of project targets, such as `["upload"]`. It is empty for
  a plain `pio run`.

Change the entries of `self.packages`, which has the same structure as
`packages` in `platform.json`:

```python
self.packages["tool-openocd"]["optional"] = False
self.packages["toolchain-gccarmnoneeabi"]["version"] = "~1.120301.0"
```

Always call `super().configure_default_packages(options, targets)`. It marks the
packages of the selected frameworks as required and, for an upload, all packages
of the type `uploader`. Code that makes an upload tool optional must come after
this call. Code that changes `self.frameworks` must come before it.

Packages that the user sets with
[`platform_packages`](../../reference/platformio-ini/env/platform-packages.md)
take priority over your changes.

### `get_boards(id_=None)` {#get-boards}

Returns the board definitions. With a board ID it returns one board, without it
a dictionary of all boards by ID. Handle both cases. Use this method to add
settings that many boards share, so that you do not repeat them in each JSON
file:

```python
def get_boards(self, id_=None):
    result = super().get_boards(id_)
    for board in [result] if id_ else result.values():
        board.manifest["upload"].setdefault("protocols", ["stlink", "serial"])
    return result
```

### `configure_debug_session(debug_config)` {#configure-debug-session}

Adjusts a debug session after PlatformIO Core has read the debug tool of the
board and before the debug server starts. `debug_config.server` is a dictionary
with `executable` and `arguments`, or `None` if the session has no server.
`debug_config.speed` comes from
[`debug_speed`](../../reference/platformio-ini/env/debug-speed.md) in the project
or from `speed` of the debug tool. This example passes it to an OpenOCD server:

```python
def configure_debug_session(self, debug_config):
    if debug_config.server and debug_config.speed:
        debug_config.server["arguments"].extend(
            ["-c", "adapter speed %s" % debug_config.speed]
        )
```

### `get_test_command(project_config, env_name, program_path)` {#get-test-command}

Returns the command that runs the unit tests in a simulator, as a list, or
`None` to test on a real board. With a command,
[`pio test`](../../reference/cli/pio-test.md) builds the tests, skips the upload,
runs the command and stops it when the tests are done. The simulator must print
the serial output of the firmware to the standard output.

- `project_config` is the configuration of the project. Read an option with
  `project_config.get("env:" + env_name, "upload_protocol")`.
- `env_name` is the name of the project environment.
- `program_path` is the full path of the test firmware.

This example runs the tests in Renode if the project sets
`upload_protocol = renode`. It needs `import os` at the top of `platform.py`,
the package `tool-renode` in `platform.json` and a Renode script for the board:

```python
def get_test_command(self, project_config, env_name, program_path):
    if project_config.get("env:" + env_name, "upload_protocol") != "renode":
        return None
    renode_dir = self.get_package_dir("tool-renode") or ""
    script = os.path.join(self.get_dir(), "misc", "renode", "acme-one.resc")
    # Renode needs a backslash before a space in a path
    return [
        os.path.join(renode_dir, "bin", "renode"),
        "--plain",
        "--disable-xwt",
        "-P", "-1",
        "-e", "include @%s" % script.replace(" ", "\\ "),
        "-e", "sysbus LoadELF @%s" % program_path.replace(" ", "\\ "),
        "-e", "start",
    ]
```

PlatformIO Core calls the method twice:

1. Before the build, to decide whether to upload. The firmware and the package
   of the simulator may not exist yet, and `program_path` is the default path,
   `firmware.elf` in the build folder. Do not read the file or check that it
   exists.
2. After the build, to get the command to run. `program_path` is now the path
   of the firmware that was built.

Return a command both times, or `None` both times.

Mark the package of the simulator as required in
[`configure_default_packages`](#configure-default-packages). The type `uploader`
is not enough, because `pio test` does not run the `upload` target when it uses a
simulator:

```python
if options.get("upload_protocol") == "renode":
    self.packages["tool-renode"]["optional"] = False
```

[`test_testing_command`](../../reference/platformio-ini/env/test-testing-command.md)
in the project takes priority over the command that you return.

Added in PlatformIO Core 7.0.0. Earlier versions do not call the method.

### `generate_sample_code(project_config, environment)` {#generate-sample-code}

Writes the first source file of a new project. This example copies it from the
`examples/` folder of the platform. It needs `import os` and `import shutil` at
the top of `platform.py`:

```python
def generate_sample_code(self, project_config, environment):
    source = os.path.join(self.get_dir(), "examples", "blink", "src", "main.c")
    target = os.path.join(project_config.get("platformio", "src_dir"), "main.c")
    if not os.path.isfile(target):
        shutil.copyfile(source, target)
```

PlatformIO Core calls the method for
[`pio project init --sample-code`](../../reference/cli/pio-project/init.md) only
if the command also has `--environment` or `--ide`.

### `on_installed()` and `on_uninstalled()` {#on-installed}

`on_installed` runs once, after the platform and its required packages are
installed. It does not run when the platform is updated. `on_uninstalled` runs
after the platform is removed. Do not read files of the platform in it: except
for a `symlink://` platform, the folder no longer exists.

## Read platform and package data {#helpers}

`PlatformBase` gives your methods these members:

| Member | Value |
| --- | --- |
| `self.packages` | The packages from `platform.json`, with your changes |
| `self.frameworks` | The frameworks from `platform.json`, or `None` |
| `self.board_config(id_)` | One board. Read a value with `board.get("build.mcu", default)`. Without a default, a missing value raises `KeyError`. |
| `self.get_dir()` | The folder of the platform |
| `self.get_package_dir(name)` | The folder of an installed package, or `None` |

## Learn from existing platforms {#existing-platforms}

- [ST STM32](https://github.com/platformio/platform-ststm32/blob/develop/platform.py)
  selects packages by framework, board and upload protocol.
- [SiFive](https://github.com/platformio/platform-sifive/blob/develop/platform.py)
  adds OpenOCD, J-Link, QEMU and Renode as debug tools in `get_boards`.
