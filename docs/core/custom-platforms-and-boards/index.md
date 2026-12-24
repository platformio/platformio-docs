---
description: Add support for your own board or development platform to PlatformIO.
---

# Custom platforms and boards

When PlatformIO does not support your hardware out of the box, you can add it:

| Guide | Use it when |
| --- | --- |
| [Create a board](./creating-board.md) | Your board uses a microcontroller that an existing development platform supports. You only describe the board in a JSON file. |
| [Create a platform](./creating-platform.md) | You need a new architecture, toolchain, upload tool or framework integration. |
| [Setup logic](./setup-logic.md) | Your platform must choose packages, complete boards or adjust debug sessions with Python code. |
| [Debugging and SVD files](./debugging-and-svd-files.md) | You want to debug the firmware of your board, with the register names of the chip. |
| [Publish and share a platform](./publish-and-share.md) | Your platform works, and other projects or people need it. |

Most custom hardware needs only a custom board.
