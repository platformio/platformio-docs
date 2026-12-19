# CLion

:::warning

Community-maintained. PlatformIO Labs does not maintain or support this integration; debugging, PlatformIO Home and unit testing may not work. For the best experience use [PlatformIO IDE](../../ide/index.md).

:::

[CLion](https://www.jetbrains.com/clion/) is a cross-platform C/C++ IDE for Linux, macOS and Windows. Refer to the [CLion documentation](https://www.jetbrains.com/clion/help/) for its features.

## Integration {#integration}

CLion reads the project's [compilation database](../../core/compile-commands.md), so code completion and analysis use the flags that PlatformIO passes to the compiler. Building and uploading stay with PlatformIO Core.

1. Open system Terminal and install [PlatformIO Core (CLI)](../../core/index.md)
2. Create new folder for your project and change directory (`cd`) to it
3. Initialize the project. Choose board `ID` using [pio boards](../cli/pio-boards.md) command or the [Boards](../../hardware/boards/index.md) catalog:

   ```bash
   pio project init --ide clion --board <ID>
   ```

4. Generate the compilation database:

   ```bash
   pio run -t compiledb
   ```

5. In CLion, choose **File > Open**, select `compile_commands.json` and open it as a project.

## Build and upload {#build-and-upload}

Run these commands in a terminal, or add them to CLion as external tools:

```bash
# Build
pio run

# Build and upload
pio run -t upload
```

## Update the project {#update}

After you change [`platformio.ini`](../platformio-ini/index.md) or add or install a library, run `pio run -t compiledb` again and reload the project in CLion.

## Arduino `.ino` files {#arduino-ino-files}

CLion does not support the Arduino files (`*.ino` and `.pde`) because they are not valid C/C++ source files: they miss includes such as `#include <Arduino.h>` and omit function declarations. See how to [convert an Arduino file to C++ manually](../../resources/faq/ino-to-cpp.md).
