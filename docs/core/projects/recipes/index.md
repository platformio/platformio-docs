---
description: How-to pages that combine platformio.ini options for common project setups.
---

# Configuration recipes

The [`platformio.ini` reference](../../../reference/platformio-ini/index.md)
describes each option on its own. These pages show how options work together
for a task, each with a complete configuration you can start from.

| Recipe | Use it when |
| --- | --- |
| [From one board to a build matrix](./build-matrix.md) | The project grows to several boards or build variants |
| [Reproducible builds](./reproducible-builds.md) | The same commit must build the same firmware on every machine and in CI |
| [Local settings out of Git](./local-settings.md) | Each developer needs their own upload port or secrets |
| [Change board settings](./board-settings.md) | Your hardware differs from the board definition, or you made your own PCB |
| [Tests on the host and on the board](./host-and-board-tests.md) | Some tests run on your computer, others on the device |
| [Flags for your code and for libraries](./code-and-library-flags.md) | Flags must reach only some of the code, or a library is built when it shouldn't be |
| [Develop a library in your project](./library-development.md) | You change a library and the project that uses it at the same time |
| [Version and Git revision in the firmware](./firmware-version.md) | The firmware must report what it was built from |
| [Several devices on one computer](./several-devices.md) | More than one board is connected at a time |
