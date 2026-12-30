---
description: "Create, build and upload a project with PlatformIO IDE for Visual Studio Code."
---

# Quick start {#quick-start}

This tutorial introduces you to the basics of PlatformIO IDE workflow and shows you a creation process of a simple "Blink" example. After finishing you will have a general understanding of how to work with projects in the IDE.

## Setting up the project {#setting-up-the-project}

1. Click on "PlatformIO Home" button on the bottom [PlatformIO Toolbar](./interface.md#ide-vscode-toolbar)

![](./img/platformio-ide-vscode-welcome.png)

2. Click on "New Project", select a board and create new PlatformIO Project

![](./img/platformio-ide-vscode-new-project.png)

3. Open `main.cpp` file from `src` folder and replace its contents with the next:

:::warning

The code below works only in pair with Arduino-based boards. See [PlatformIO Project Examples](https://github.com/platformio/platformio-examples) repository for other pre-configured projects.

:::

```cpp
/**
 * Blink
 *
 * Turns on an LED on for one second,
 * then off for one second, repeatedly.
 */
#include "Arduino.h"

// Set LED_BUILTIN if it is not defined by Arduino framework
// #define LED_BUILTIN 13

void setup()
{
  // initialize LED digital pin as an output.
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop()
{
  // turn the LED on (HIGH is the voltage level)
  digitalWrite(LED_BUILTIN, HIGH);

  // wait for a second
  delay(1000);

  // turn the LED off by making the voltage LOW
  digitalWrite(LED_BUILTIN, LOW);

   // wait for a second
  delay(1000);
}
```

![](./img/platformio-ide-vscode-blink-project.png)

4. Build your project with `ctrl+alt+b` hotkey (see all Key Bindings in "User Guide" section below) or using "Build" button on the [PlatformIO Toolbar](./interface.md#ide-vscode-toolbar)

![](./img/platformio-ide-vscode-build-project.png)

---

**Further for reading**

- [Tutorials and Examples](../get-started/tutorials/index.md) (step-by-step tutorials with debugging and unit testing)
- Learn more about [PlatformIO Toolbar](./interface.md#ide-vscode-toolbar) and other commands (Upload, Clean, Serial Monitor) below
- [Serial Port Monitor](./serial-monitor.md#ide-vscode-serial-port-monitor)
- [`platformio.ini`](../reference/platformio-ini/index.md) (change [upload_port](../reference/platformio-ini/env/upload-port.md), configure [build_flags](../reference/platformio-ini/env/build-flags.md), add library dependencies [lib_deps](../reference/platformio-ini/env/lib-deps.md), etc.)

**Happy coding with PlatformIO!**
