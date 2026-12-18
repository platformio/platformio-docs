---
description: "Debug firmware with PlatformIO: breakpoints, variables, peripheral registers and memory, with debug probes or simulators."
---

# Debugging

PlatformIO debugs firmware on the target with almost no configuration. It
knows, for each board and debug probe, which debug server to start and how to
configure it, so you only choose the probe and start debugging. It works on
Windows, macOS and Linux, with 900+ boards, on-board and external debug
probes, and simulators.

- [Start debugging](./quick-start.md): connect a probe and start a session.
- [Configuration](./configuration.md): the options that change how a session starts.
- [Debug probes](./probes/index.md): the supported probes and simulators.
- [Debug unit tests](./unit-tests.md): debug a test suite instead of the firmware.
- [Supported platforms, frameworks and boards](./supported.md): boards that work with the debugger.

## Tutorials {#tutorials}

- [Arduino on ESP32-DevKitC](../get-started/tutorials/espressif32/arduino-debugging-unit-testing.md)
- [ESP-IDF on ESP32-DevKitC](../get-started/tutorials/espressif32/espidf-debugging-unit-testing-analysis.md)
- [STM32Cube HAL on Nucleo-F401RE](../get-started/tutorials/ststm32/stm32cube-debugging-unit-testing.md)
- [Arduino on Nordic nRF52-DK](../get-started/tutorials/nordicnrf52/arduino-debugging-unit-testing.md)
- [Zephyr on Nordic nRF52-DK](../get-started/tutorials/nordicnrf52/zephyr-debugging-unit-testing-inspect.md)
- Community: [Arduino in-circuit debugging with PlatformIO](https://medium.com/@manuel.bl/arduino-in-circuit-debugging-with-platformio-9f699da57ddc),
  [the PlatformIO debugger on the ESP32 with an ESP-Prog](https://www.hackster.io/brian-lough/use-the-platformio-debugger-on-the-esp32-using-an-esp-prog-f633b6)
