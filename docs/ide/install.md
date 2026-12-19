---
description: "Install PlatformIO IDE in Visual Studio Code, install the shell commands and configure a proxy server."
---

# Install PlatformIO IDE

Install PlatformIO IDE for Visual Studio Code, its shell commands and a proxy server configuration.

## Installation {#installation}

:::note

Note that you do not need to install [PlatformIO Core (CLI)](../core/index.md) separately if you are going to use PlatformIO IDE for VSCode. [PlatformIO Core (CLI)](../core/index.md) is built into PlatformIO IDE and you will be able to use it within PlatformIO IDE Terminal.

**Git:** If you are going to use Git for installing upstream development platforms, cloning external projects, installing library dependencies from a repository, please ensure that `git --version` command works from a system terminal. Otherwise, please install a [Git client](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git).

**Linux Users:** To ensure a smooth experience with PlatformIO, it is essential to have the [python3-venv](https://github.com/platformio/platformio-core-installer/issues/85) package installed on your system.

:::

0. [Download](https://code.visualstudio.com) and install official Microsoft Visual Studio Code. PlatformIO IDE is built on top of it
1. **Open** VSCode Package Manager
2. **Search** for the official `platformio ide` [extension](https://marketplace.visualstudio.com/items?itemName=platformio.platformio-ide)
3. **Install** PlatformIO IDE.

![](./img/platformio-ide-vscode-pkg-installer.png)

## Install shell commands {#install-shell-commands}

See PlatformIO Core [Install Shell Commands](../core/install/shell-commands.md).

## Proxy server support {#proxy-server-support}

There are two options how to configure a proxy server:

1. Open [VSCode Settings](https://code.visualstudio.com/docs/getstarted/settings) and search for "Proxy". Please set "Http: Proxy" and disable "Http: Proxy Strict SSL".
2. Configure PlatformIO Core [Proxy Configuration](../core/install/proxy-configuration.md).
