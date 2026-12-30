# NetBeans

:::warning

Community-maintained. PlatformIO Labs does not maintain or support this integration; debugging, PlatformIO Home and unit testing may not work. For the best experience use [PlatformIO IDE](../../ide/index.md).

:::

[NetBeans](https://netbeans.apache.org/) is an integrated development environment (IDE) with C/C++ support. Install the C/C++ plugins to use it with PlatformIO.

:::warning

The NetBeans from some Linux package repositories may be a Flatpak version. A Flatpak cannot access the PlatformIO CLI. Use the native version of NetBeans.

:::

![](./img/ide-platformio-netbeans.png)

## Integration {#integration}

Integration process consists of these steps:

1. Open system Terminal and install [PlatformIO Core (CLI)](../../core/index.md)
2. Create new folder for your project and change directory (`cd`) to it
3. Generate a project using PlatformIO Core Project Generator ([`pio project init --ide`](../cli/pio-project/init.md#cmdoption-pio-project-init-ide))
4. Import project in IDE.

### Project generator {#project-generator}

Choose board `ID` using [pio boards](../cli/pio-boards.md) command or the [Boards](../../hardware/boards/index.md) catalog and generate project via [`pio project init --ide`](../cli/pio-project/init.md#cmdoption-pio-project-init-ide) command:

```bash
pio project init --ide netbeans --board <ID>

# For example, generate project for Arduino UNO
pio project init --ide netbeans --board uno
```

Then:

1. Open this project via `Menu: File > Open Project...`
2. Add new files to `src` directory (`*.c, *.cpp, *.ino, etc.`) via right-click on `src` folder in the "Projects" pane
3. Build project using `Menu: Run > Build Project`
4. Upload firmware using `Menu: Run > Run Project`

:::warning

The libraries which are added, installed or used in the project after generating process won't be reflected in IDE. To fix it you need to reinitialize project using [pio project init](../cli/pio-project/init.md) (repeat it).

:::

## Articles / manuals {#articles-manuals}

- Feb 22, 2016 - **Grzegorz Hołdys** - [How to Integrate PlatformIO with Netbeans](http://www.instructables.com/id/How-to-Integrate-PlatformIO-With-Netbeans/)
