---
sidebar_label: "Installer errors"
description: What each error code of the PlatformIO Core installer script means and how to fix it.
---

# Installer script errors

When the [installer script](./installer-script.md) fails, it prints a code in
parentheses, one next step and a link to this page. Find your code below.

:::info

These codes belong to version 2.0.0 and later of the installer script. To see
yours, run `python3 get-platformio.py --version`.

:::

```text
error: cannot reach pypi.org (network)
PlatformIO Core 7.0.0 still works. Nothing changed.
Next: check the internet connection. Behind a proxy, set HTTPS_PROXY, then run this command again.
Help: https://go.piolabs.com/install/network
Log: /home/anna/.platformio/.cache/installer.log
```

The second line tells you the state of PlatformIO Core. If you had a working
installation before, the script brings it back after a failure.

The commands on this page use `python3`. On Windows, use `python` instead.

| Code | Problem |
| --- | --- |
| [`python`](#python) | No suitable Python |
| [`system`](#system) | The operating system is not supported |
| [`sudo`](#sudo) | The script runs with `sudo` |
| [`busy`](#busy) | Another installer is still working |
| [`in-use`](#in-use) | Another program uses files of PlatformIO Core |
| [`permission`](#permission) | No right to write to a folder |
| [`disk-full`](#disk-full) | The disk is full |
| [`network`](#network) | The package index cannot be reached |
| [`proxy`](#proxy) | The proxy refuses the connection or is a SOCKS proxy |
| [`certificate`](#certificate) | A TLS certificate cannot be checked |
| [`package`](#package) | The package index does not offer this version |
| [`blocked`](#blocked) | A rule of the computer blocks a program |
| [`core`](#core) | The new PlatformIO Core does not start |
| [`cancelled`](#cancelled) | The installation was stopped |
| [`internal`](#internal) | An unexpected error |

## `python`: no suitable Python {#python}

PlatformIO Core needs Python 3.9 or later. The script checks the Python that
runs it, then searches the folders in `PATH`. It does not use Python from
Conda, MSYS2 or Cygwin, or a 32-bit Python on Windows.

1. [Install Python](../../resources/faq/install-python.md) from
   [python.org](https://www.python.org/downloads/) or with the package manager
   of your system.
2. Open a new terminal and run the script again.

If Python is installed in a folder that is not in `PATH`, name it:

```bash
python3 get-platformio.py --python /path/to/python3
```

If you already use `--python`, the error message says why the script cannot use
that Python.

## `system`: the system is not supported {#system}

The script works on Linux, macOS and 64-bit Windows. It does not work on
Android, on 32-bit Windows, or with the Python of Cygwin or MSYS2.

On Windows, if you use a Cygwin or MSYS2 terminal, open PowerShell or Command
Prompt and use [Python from python.org](../../resources/faq/install-python.md#windows).

## `sudo`: the script runs with `sudo` {#sudo}

PlatformIO Core lives in your home folder and needs no administrator rights.
With `sudo`, its files would belong to `root`, and you could not use or upgrade
it later. Run the same command without `sudo`:

```bash
python3 get-platformio.py
```

If you then get the error `permission`, an earlier command already left files
of `root`. See [`permission`](#permission).

## `busy`: another installer is working {#busy}

Only one installer can work at a time. This one waited for 10 minutes. The
other one can run in another terminal or in your IDE.

1. Wait until it is done, or close it.
2. Run the script again.

If you cannot find it, restart the computer. The lock does not outlive the
program that holds it, so you do not need to delete a file.

## `in-use`: files are in use {#in-use}

On Windows, a program that runs from PlatformIO Core or has one of its files
open prevents the replacement of its environment.

1. Close VS Code and other IDEs, serial monitors, PlatformIO Home, and every
   terminal where you used `pio`.
2. Run the script again.

If the error stays, open Task Manager, select **Details**, and end the
`python.exe`, `pio.exe` and `platformio.exe` processes that belong to
PlatformIO, or restart the computer.

## `permission`: no right to write {#permission}

Your user cannot write to the folder that the error names. Most often, an
earlier command with `sudo` left files that belong to `root`.

On macOS and Linux, take the folder back:

```bash
sudo chown -R "$(id -u):$(id -g)" ~/.platformio
```

On Windows, right-click the folder, select **Properties** > **Security**, and
check that your user has **Full control**. If you started the installation as an
administrator before, the files can belong to that account.

If you may not write to this place at all, choose another folder with
[`PLATFORMIO_CORE_DIR`](../../reference/environment-variables.md#envvar-PLATFORMIO_CORE_DIR).
Set the variable permanently, because PlatformIO Core needs it at every start.

## `disk-full`: the disk is full {#disk-full}

Free some space, then run the script again. During an upgrade, the old and the
new environment exist at the same time.

If PlatformIO Core still works, it can remove cached and unused packages:

```bash
pio system prune
```

The disk can also be a quota of your account or a small partition with the
folder for temporary files.

## `network`: the package index cannot be reached {#network}

The script downloads PlatformIO Core from [PyPI](https://pypi.org), the Python
package index.

1. Open [https://pypi.org/simple/platformio/](https://pypi.org/simple/platformio/)
   in a browser on the same computer. If it does not open, check your internet
   connection, VPN and firewall.
2. If you are behind a proxy, set `HTTPS_PROXY`. See [`proxy`](#proxy).
3. Run the script again. A short interruption also causes this error.

If PyPI is blocked or slow in your network, use a mirror:

```bash
# macOS and Linux
export PIP_INDEX_URL="https://mirror.example.com/simple"
```

```powershell
# Windows PowerShell
$env:PIP_INDEX_URL = "https://mirror.example.com/simple"
```

Replace the address with the one of a mirror that you or your company trust:
the programs that you install come from there.

## `proxy`: the proxy does not work {#proxy}

The proxy asks for a user name and a password, refuses them, or is a SOCKS
proxy. The script supports HTTP proxies only.

Set the address of your HTTP proxy, with the login if it needs one:

```bash
# macOS and Linux
export HTTPS_PROXY="http://user:password@proxy.example.com:3128"
```

```powershell
# Windows PowerShell
$env:HTTPS_PROXY = "http://user:password@proxy.example.com:3128"
```

- Write special characters in the password in their encoded form, for example
  `%40` for `@`.
- If `ALL_PROXY` or `HTTPS_PROXY` contains a `socks5://` address, remove it for
  the installation.

For PlatformIO Core itself, see [Configure a proxy](./proxy-configuration.md).

## `certificate`: a certificate cannot be checked {#certificate}

Some companies and antivirus programs inspect encrypted connections and replace
the certificate of the package index with their own. The script does not know
that certificate.

Ask your IT department for the certificate file (PEM format), then name it:

```bash
# macOS and Linux
export PIP_CERT="/path/to/company.pem"
```

```powershell
# Windows PowerShell
$env:PIP_CERT = "C:\path\to\company.pem"
```

- If you already set `PIP_CERT` or `REQUESTS_CA_BUNDLE`, check that the file
  exists and that you can read it.
- Check the date and the time of the computer. With a wrong date, every
  certificate looks invalid.

## `package`: the version is not available {#package}

The package index answers, but it does not offer the version you asked for, or
it refuses the request.

- With `--core-version`, check that the version exists in the
  [release history](https://pypi.org/project/platformio/#history).
- The error names the package index. If it is not `pypi.org`, a setting of pip
  leads to a mirror: the variable `PIP_INDEX_URL` or a configuration file.
  The mirror can be incomplete or need a login. Ask the people who run it, or
  remove the setting.

  To see the settings of pip, run:

  ```bash
  python3 -m pip config list
  ```

## `blocked`: a program is blocked {#blocked}

Windows, an antivirus program or a rule of your company does not allow a
program to start. The number in the log tells you which one:

| Number | Cause | What to do |
| --- | --- | --- |
| `WinError 4551` | Smart App Control or App Control for Business | Use [Python from python.org](../../resources/faq/install-python.md#windows), whose programs are signed, and run the script again |
| `WinError 1260` | A group policy of your company | Ask your IT department to allow Python and the folder `.platformio` |
| `WinError 225` | The antivirus program | Look at its history, and report a false alarm to its vendor |

The log is in `.platformio\.cache\installer.log` in your user folder.

### `pio.exe` is blocked, but PlatformIO Core works {#blocked-pio-exe}

Sometimes the installation ends well, with this warning:

```text
warning: Windows does not start pio.exe (WinError 4551). Core works with: ...
```

`pio.exe` is a small program that is created on your computer, so it has no
signature. PlatformIO Core itself works. Start it with Python:

```powershell
& "$env:USERPROFILE\.platformio\penv\Scripts\python.exe" -m platformio --version
```

Use this command instead of `pio`, with the same arguments. You do not need to
turn off Smart App Control.

## `core`: the new version does not start {#core}

The installation ended, but the new PlatformIO Core does not start. If you had
a working version, the script brought it back.

1. Run the script again. An antivirus program can have disturbed the first try.
2. Install an earlier version, for example 6.2.0:

   ```bash
   python3 get-platformio.py --core-version 6.2.0
   ```

3. Report the problem, as described in [`internal`](#internal).

## `cancelled`: the installation was stopped {#cancelled}

You pressed `Ctrl+C`, or the system stopped the script. Nothing is broken: a
working PlatformIO Core comes back. To install or upgrade, run the same command
again.

## `internal`: an unexpected error {#internal}

The script does not know this error. Its last message and the log often show the
cause:

- macOS and Linux: `~/.platformio/.cache/installer.log`
- Windows: `%USERPROFILE%\.platformio\.cache\installer.log`

To report it, open the address in the line `Report:` of the output. It fills in
a new issue on
[GitHub](https://github.com/platformio/platformio-core-installer/issues) with
the code, the versions and the end of the log. You see the text before you send
it. The script sends nothing by itself, and it removes user names and passwords
from the log, but read the text before you publish it.
