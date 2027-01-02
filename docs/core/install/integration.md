---
sidebar_label: "Integrate into your application"
description: Install PlatformIO Core automatically from your IDE extension, plugin or application with the installer script.
---

# Integrate PlatformIO Core into your application

This page is for developers of IDE extensions, plugins and other applications
that need PlatformIO Core on the user's computer. Use the
[installer script](./installer-script.md) to check for an existing installation
and install PlatformIO Core when it is missing.

:::info

This page describes version 2.0 of the installer script. It does not support the
commands and options of version 1.x, such as `check core` and `--dump-state`. If
your application needs them, stay with
[version 1.2.2](https://raw.githubusercontent.com/platformio/platformio-core-installer/v1.2.2/get-platformio.py).

:::

## Prerequisites {#prerequisite}

### Python {#python-interpreter}

The installer script starts with Python 3.6 or later, but PlatformIO Core needs
Python 3.9 or later. When an older Python starts the script, it searches `PATH`
for a newer one. If the user's computer has no suitable Python, either:

- ask the user to [install Python](../../resources/faq/install-python.md), or
- on Windows or macOS, download a portable Python from the
  [PlatformIO Registry](https://api.registry.piolabs.com/v3/packages/platformio/tool/python-portable),
  unpack it into your application's folder, and run the installer script with it.

### The installer script {#installer-script}

Bundle `get-platformio.py` from a
[release](https://github.com/platformio/platformio-core-installer/releases)
with your application, or download the recommended version on demand from
`https://go.piolabs.com/get-platformio.py`.

To list its commands and options:

```bash
python get-platformio.py --help
```

## Workflow {#workflow}

### 1. Check for an existing installation {#step-1-where-is-platformio-core-installed}

Each time your application starts, check the state of PlatformIO Core. This
changes nothing and needs no network:

```bash
python get-platformio.py status --json
```

Example output on macOS:

```json
{
  "schema": 1,
  "status": "ready",
  "command": ["/Users/anna/.platformio/penv/bin/python", "-m", "platformio"],
  "core_version": "7.0.0",
  "core_dir": "/Users/anna/.platformio",
  "penv_dir": "/Users/anna/.platformio/penv",
  "penv_bin_dir": "/Users/anna/.platformio/penv/bin",
  "python_exe": "/Users/anna/.platformio/penv/bin/python",
  "python_version": "3.13.18",
  "installer_version": "2.0.0",
  "warning": null,
  "error": null
}
```

- `status` is `ready`, `missing` or `broken`.
- `command` starts PlatformIO Core. Add your arguments to it. Prefer it to
  `pio.exe` and `platformio.exe`, which
  [Windows can block](./errors.md#blocked-pio-exe).
- `core_version` and `python_version` are `null` unless `status` is `ready`.

### 2. Install PlatformIO Core {#step-2-install-platformio-core}

If `status` is `missing` or `broken`, run the script without a command. It
installs PlatformIO Core or repairs it, and prints the same JSON object:

```bash
python get-platformio.py --json
```

The result goes to stdout, progress messages to stderr. The script never asks a
question.

### 3. Upgrade PlatformIO Core {#upgrade}

```bash
python get-platformio.py upgrade --json
```

An upgrade builds a new environment, so close the processes of PlatformIO Core
that your application started. Python packages that the user installed into the
old environment are gone afterwards. If the upgrade fails, the old PlatformIO
Core comes back: `status` is then `ready`, and `error` is set.

## Errors {#errors}

`error` describes the last run:

| Field | Description |
| --- | --- |
| `code` | The [error code](./errors.md), for example `network`. New versions can add codes. |
| `message` | What happened |
| `hint` | One next step for the user |
| `help` | The address of the help page |

`warning` is a text for the user when PlatformIO Core works, but something else
does not.

| Exit code | Meaning |
| --- | --- |
| `0` | PlatformIO Core is ready |
| `1` | The command failed |
| `2` | Wrong command line; no JSON object is printed |
| `3` | Only from `status`: PlatformIO Core is missing or broken |
