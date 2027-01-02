---
description: Install a Python interpreter for PlatformIO Core on Linux, macOS and Windows.
---

# Install a Python interpreter

[PlatformIO Core](../../core/index.md) needs Python 3.9 or
later. macOS and most Linux distributions include Python; on Windows, you
usually need to install it. Download the latest version from
[python.org](https://www.python.org/downloads/), and note the following.

## Linux {#linux}

Use the Python of your distribution if it is 3.9 or later. The
[installer script](../../core/install/installer-script.md) does not need the
`python3-venv` package on Debian, Ubuntu and their derivatives.

## macOS {#macos}

The python.org installer shows "Important Information" about SSL/TLS
certificates. Run **Install Certificates.command** as described there.
Otherwise, PlatformIO cannot download packages, libraries and toolchains.

## Windows {#windows}

In the installer, select **Add Python to PATH**; otherwise, the `python`
command is not available.

![Python installer with the Add Python to PATH option](./img/python-installer-add-path.png)
