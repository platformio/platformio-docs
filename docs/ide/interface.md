---
description: "The PlatformIO toolbar, access to PlatformIO Core (CLI) and key bindings of PlatformIO IDE."
---

# Interface

The PlatformIO toolbar, access to PlatformIO Core (CLI) and key bindings of PlatformIO IDE.

<a id="ide-vscode-toolbar"></a>

## PlatformIO toolbar {#platformio-toolbar}

PlatformIO IDE Toolbar is located in VSCode Status Bar (left corner) and contains quick access buttons for the popular commands. Each button contains hint (delay mouse on it).

![](./img/platformio-ide-vscode-toolbar.png)

1. [PlatformIO Home](./platformio-home.md)
2. PlatformIO: Build
3. PlatformIO: Upload
4. PlatformIO: Clean
5. [Serial Port Monitor](../reference/cli/pio-device/monitor.md)
6. [PlatformIO Core (CLI)](../core/index.md)
7. Project environment switcher (if more than one environment is available). See [Section \[env\]](../reference/platformio-ini/env/index.md) of [`platformio.ini`](../reference/platformio-ini/index.md) .

You can override default buttons and create your own toolbar. See `platformio-ide.toolbar` in [Settings](./settings.md#ide-vscode-settings).

<a id="ide-vscode-pio-core-cli"></a>

## PlatformIO core (CLI) {#platformio-core-cli}

There are 2 ways how to access [PlatformIO Core (CLI)](../core/index.md):

1. "Terminal" icon on the [PlatformIO Toolbar](#ide-vscode-toolbar)

   ![](./img/platformio-ide-vscode-toolbar-terminal.png)

2. Left Activity Bar > PlatformIO (ant icon) > Quick Access > Miscellaneous > PlatformIO Core CLI

   ![](./img/platformio-ide-vscode-cli-access.png)

<a id="ide-vscode-keybindings"></a>

## Key bindings {#key-bindings}

- `ctrl+alt+b` / `cmd-shift-b` / `ctrl-shift-b` Build Project
- `cmd-shift-d` / `ctrl-shift-d` Debug project
- `ctrl+alt+u` Upload Firmware
- `ctrl+alt+s` Open [Serial Port Monitor](../reference/cli/pio-device/monitor.md)

You can override existing key bindings  or add a new in VSCode. See official documentation [Key Bindings for Visual Studio Code](https://code.visualstudio.com/docs/getstarted/keybindings).
