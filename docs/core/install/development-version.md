---
description: Install the development version of PlatformIO Core from the develop branch, and switch back to stable.
---

# Install the development version

The development version is built from the `develop` branch of
[PlatformIO Core](https://github.com/platformio/platformio-core). Use it to try
fixes and features before they are released.

## In PlatformIO IDE {#in-platformio-ide}

In VS Code, set
[`platformio-ide.useDevelopmentPIOCore`](../../ide/settings.md#platformio-ide-usedevelopmentpiocore)
to `true` in the [settings](../../ide/settings.md), then restart
VS Code.

## From the command line {#from-the-command-line}

Switch an existing installation to the development version:

```bash
pio upgrade --dev
```

If you installed PlatformIO Core with the
[installer script](./installer-script.md), you can also run:

```bash
python3 get-platformio.py --core-version dev
```

Or install it with pip:

```bash
python -m pip install -U https://github.com/platformio/platformio-core/archive/develop.zip
```

The development version does not update itself with every commit. To get the
latest [changes](https://github.com/platformio/platformio-core/commits/develop),
run one of the commands above again.

## Return to the stable version {#return-to-the-stable-version}

```bash
pio upgrade --stable
```

If your version does not have the `--stable` option, reinstall PlatformIO Core
with pip:

```bash
python -m pip uninstall platformio
python -m pip install -U platformio
```
