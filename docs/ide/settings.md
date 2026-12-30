---
description: "All platformio-ide.* settings of PlatformIO IDE for Visual Studio Code."
---

# Settings {#settings}

<a id="ide-vscode-settings"></a>

[How to configure VSCode settings?](https://code.visualstudio.com/docs/getstarted/settings)

## `platformio-ide.activateProjectOnTextEditorChange` {#platformio-ide-activateprojectontexteditorchange}

Automatically activate project depending on an active opened text editor. The default value is `false`.

## `platformio-ide.autoOpenPlatformIOIniFile` {#platformio-ide-autoopenplatformioinifile}

Automatically open the [`platformio.ini`](../reference/platformio-ini/index.md) file from a project when no other editors are opened. The default value is `true`.

## `platformio-ide.autoCloseSerialMonitor` {#platformio-ide-autocloseserialmonitor}

If true, automatically close [pio device monitor](../reference/cli/pio-device/monitor.md) before uploading/testing. The default value is `true`.

## `platformio-ide.autoRebuildAutocompleteIndex` {#platformio-ide-autorebuildautocompleteindex}

If true, automatically rebuild the C/C++ Project Index when [`platformio.ini`](../reference/platformio-ini/index.md) is changed or when new libraries are installed. The default value is `true`.

## `platformio-ide.showEditorTitleShortcuts` {#platformio-ide-showeditortitleshortcuts}

Show Build, Upload, Clean, and other buttons in the editor title bar. The default value is `true`.

## `platformio-ide.autoPreloadEnvTasks` {#platformio-ide-autopreloadenvtasks}

Automatically preload ALL project environment tasks. The default value is `false`.

## `platformio-ide.customPATH` {#platformio-ide-custompath}

Custom PATH for the `platformio` command. Paste here the result of `echo $PATH` (Unix) / `echo %PATH%` (Windows) command by typing into your system terminal if you prefer to use a custom version of [PlatformIO Core (CLI)](../core/index.md). The default value is `null`, meaning PlatformIO looks for the `platformio` command in the system path.

## `platformio-ide.reopenSerialMonitorDelay` {#platformio-ide-reopenserialmonitordelay}

Configure the time in milliseconds before reopening the Serial Port Monitor. The default value is `0`, which means to reopen instantly.

## `platformio-ide.useBuiltinPython` {#platformio-ide-usebuiltinpython}

Use a portable Python 3 Interpreter if available. The default value is `true`.

## `platformio-ide.useBuiltinPIOCore` {#platformio-ide-usebuiltinpiocore}

If true, use the built-in [PlatformIO Core (CLI)](../core/index.md). The default value is `true`.

## `platformio-ide.useDevelopmentPIOCore` {#platformio-ide-usedevelopmentpiocore}

If true, use the development version of [PlatformIO Core (CLI)](../core/index.md). The default value is `false`.

## `platformio-ide.disablePIOHomeStartup` {#platformio-ide-disablepiohomestartup}

Disable showing PlatformIO Home at startup. The default value is `false`.

## `platformio-ide.pioHomeServerHttpHost` {#platformio-ide-piohomeserverhttphost}

PlatformIO Home server HTTP host.The default is `127.0.0.1`, but in case of dockerized environments `0.0.0.0`.

## `platformio-ide.pioHomeServerHttpPort` {#platformio-ide-piohomeserverhttpport}

PlatformIO Home server HTTP port. The default value `0` automatically assigns a free port in the range \[45000..45999\]).

## `platformio-ide.customPyPiIndexUrl` {#platformio-ide-custompypiindexurl}

Custom base URL of the Python Package Index (default `https://pypi.org/simple`).

## `platformio-ide.toolbar` {#platformio-ide-toolbar}

Configure your own [PlatformIO Toolbar](./interface.md#ide-vscode-toolbar) with your own buttons and attach commands to them. There is no limitation to command scope. You can use [Built-in VSCode Commands](https://code.visualstudio.com/api/references/commands) or commands from your 3rd party favorite extensions.

The button can be text, an icon, or a mix of them. The list of supported icons is documented in [VSCode Icon Listing](https://code.visualstudio.com/api/references/icons-in-labels#icon-listing). You can have different toolbars per workspace thanks to the [User and Workspace Settings](https://code.visualstudio.com/docs/getstarted/settings).

**Example**

```javascript
{
  "platformio-ide.toolbar": [
    {
      "text": "$(arrow-right)",
      "tooltip": "Upload and Monitor the active environment",
      "commands": "platformio-ide.uploadAndMonitor"
    },
    {
      "text": "Outdated",
      "tooltip": "List outdated packages for the activate environment",
      "commands": [
        {
          "id": "workbench.action.tasks.runTask",
          "args": "PlatformIO: Outdated (${command:platformio-ide.activeEnvironment})"
        }
      ]
    },
    {
      "text": "$(list-selection)",
      "tooltip": "List devices",
      "commands": [
        {
          "id": "platformio-ide.runPIOCoreCommand",
          "args": "pio device list"
        }
      ]
    },
    {
      "text": "$(plug)",
      "commands": [
        {
          "id": "platformio-ide.runPIOCoreCommand",
          "args": "pio device monitor --filter time"
        }
      ]
    },
    {
      "text": "$(terminal)",
      "commands": [
        {
          "id": "workbench.action.terminal.sendSequence",
          "args": {
            "text": "echo 1\n"
          }
        }
      ]
    }
  ]
}
```
