---
sidebar_label: "Troubleshooting"
description: Fix common problems when installing and running PlatformIO Core.
---

# Troubleshoot the installation

Solutions to common installation problems. For board connection problems,
first check the basics:

- **Linux:** install the [udev rules](./udev-rules.md).
- **Windows:** install the USB driver from the board manufacturer.

If the installer script fails, report it on
[GitHub](https://github.com/platformio/platformio-core-installer/issues).

<a id="multiple-pio-cores-issue"></a>

## More than one PlatformIO Core is installed {#multiple-platformio-cores-in-a-system}

Several installations of PlatformIO Core on one computer (for example, one
from pip and one from PlatformIO IDE) cause unpredictable errors. Keep one.

If you use PlatformIO IDE, use its built-in PlatformIO Core:

1. In VS Code, set
   [`platformio-ide.useBuiltinPIOCore`](../../ide/settings.md#platformio-ide-usebuiltinpiocore)
   to `true`.
2. In a system terminal (not the IDE terminal), remove the other
   installations:

   ```bash
   python -m pip uninstall platformio

   # if you installed it with Homebrew
   brew uninstall platformio
   ```

3. To use the IDE's PlatformIO Core from other terminals,
   [install the shell commands](./shell-commands.md).

## `pio` is not recognized as a command {#platformio-is-not-recognized-as-an-internal-or-external-command}

The terminal cannot find PlatformIO Core in your `PATH`.

- In PlatformIO IDE, check that
  [`platformio-ide.useBuiltinPIOCore`](../../ide/settings.md#platformio-ide-usebuiltinpiocore)
  is `true`.
- Outside the IDE, [install the shell commands](./shell-commands.md).
- If you set `PATH` in your shell profile, append to it instead of replacing
  it. `export PATH="/my/custom/path"` hides every other folder; use
  `export PATH="/my/custom/path:$PATH"`.

## PlatformIO cannot find a working Python interpreter on Linux

If PlatformIO IDE reports that it cannot find a working Python interpreter,
check whether that interpreter can create a virtual environment. With Visual
Studio Code Remote SSH, run the check on the remote host where the extension
runs. Use the same Python executable you selected in PlatformIO IDE; replace
`python3` with its full path if needed.

```bash
probe_dir=$(mktemp -d)
python3 -m venv "$probe_dir/venv"
```

If this reports that `venv` or `ensurepip` is unavailable on Debian or Ubuntu,
install the [venv package for your Python interpreter](../../resources/faq/install-python.md#linux)
on that host. If you use a version-specific system Python, the error may name
the matching package, such as `python3.13-venv`. Retry the check, then restart
PlatformIO IDE to retry the installation.

## `ImportError: cannot import name _remove_dead_weakref` {#importerror-cannot-import-name-remove-dead-weakref}

On Windows, this error means several Python installations conflict with each
other. Reinstall Python:

1. Open **Settings > Apps > Installed apps** and uninstall every Python
   version.
2. [Install the latest Python](../../resources/faq/install-python.md).
3. Delete the `C:\Users\<your user name>\.platformio` and `C:\.platformio`
   folders, if they exist.
4. Restart PlatformIO IDE, or run the [installer script](./installer-script.md)
   again.
