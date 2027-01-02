---
description: Install, upgrade or repair PlatformIO Core in an isolated Python environment with the official installer script.
---

# Install with the installer script

The [installer script](https://github.com/platformio/platformio-core-installer)
installs PlatformIO Core into its own Python virtual environment, isolated from
the rest of your system. This is the recommended method for workstations.

Everything lives in one folder,
[`core_dir`](../../reference/platformio-ini/platformio/core-dir.md), which is
`~/.platformio` by default. The script does not change your `PATH` or another
Python.

:::warning

Do not use `sudo` or an administrator account. PlatformIO does not need
elevated privileges, and installing with them causes permission errors later.

:::

## Before you begin {#before-you-begin}

You need Python 3.9 or later. See [System requirements](./requirements.md).

## macOS and Linux {#super-quick-macos-linux}

Run in a terminal:

```bash
curl -fsSL -o get-platformio.py https://go.piolabs.com/get-platformio.py
python3 get-platformio.py
```

If you do not have `curl`, download the script with `wget`:

```bash
wget -O get-platformio.py https://go.piolabs.com/get-platformio.py
python3 get-platformio.py
```

## Windows {#local-download-macos-linux-windows}

Run in PowerShell:

```powershell
Invoke-WebRequest https://go.piolabs.com/get-platformio.py -OutFile get-platformio.py
python get-platformio.py
```

You can also save
[get-platformio.py](https://go.piolabs.com/get-platformio.py) with your browser
and run it in the folder where you saved it. This works on macOS and Linux too.

## Next steps {#next-steps}

The installer does not add `pio` to your `PATH`. To run `pio` from any
terminal, [install the shell commands](./shell-commands.md).

## Upgrade, check or repair {#upgrade}

On Windows, use `python` instead of `python3`.

| Command | What it does |
| --- | --- |
| `python3 get-platformio.py` | Installs PlatformIO Core, or repairs it. Changes nothing when it works. |
| `python3 get-platformio.py upgrade` | Builds a clean new environment with the newest PlatformIO Core |
| `python3 get-platformio.py status` | Shows the state; changes nothing |

If an installation or an upgrade fails, the PlatformIO Core that you had comes
back. The script prints an error code; see
[Installer script errors](./errors.md).

:::warning

`upgrade` and a repair build a new environment. Python packages that you
installed into the old one yourself, for example with `pip install`, are gone
afterwards. Install them again. Your projects, development platforms and
libraries stay.

:::

## Options {#options}

| Option | Description |
| --- | --- |
| `--core-version VERSION` | Install an exact version, for example `6.2.0`, or `dev` for the [development version](./development-version.md) |
| `--python PATH` | Use this Python for PlatformIO Core |
| `--verbose` | Show the output of pip |
| `--json` | Print the result as JSON, for [other programs](./integration.md) |

To go back to an earlier version, name it:

```bash
python3 get-platformio.py --core-version 6.2.0
```

To install into another folder, set
[`PLATFORMIO_CORE_DIR`](../../reference/environment-variables.md#envvar-PLATFORMIO_CORE_DIR).
Behind a proxy, set `HTTPS_PROXY`. The variables of pip, such as
`PIP_INDEX_URL` and `PIP_CERT`, also work.
