---
description: "Use PlatformIO Core with an editor other than PlatformIO IDE: what you lose, how to connect an editor and the editors with a page."
---

# Third-party IDEs

PlatformIO Core works with other editors and IDEs. These integrations are
community-maintained: PlatformIO Labs does not maintain or support them. For the
best experience use [PlatformIO IDE](../../ide/index.md).

## What you lose outside PlatformIO IDE {#what-you-lose}

An editor that is not PlatformIO IDE does not have:

- the debugging interface (see [Debugging](../../debugging/index.md) for
  debugging from the command line);
- [project tasks](../../ide/projects.md) and the PlatformIO toolbar;
- [PlatformIO Home](../../ide/platformio-home.md) inside the editor (run it
  with [`pio home`](../cli/pio-home.md));
- the test explorer (run tests with [`pio test`](../cli/pio-test.md)).

## Connect an editor {#connect}

There are two ways:

- Generate project files for the editor with
  [`pio project init --ide <name>`](../cli/pio-project/init.md#cmdoption-pio-project-init-ide).
  Run the command again after you change `platformio.ini`, add a library or
  install one.
- Point the editor to the project's
  [compilation database](../../core/compile-commands.md),
  `compile_commands.json`.

## Editors {#editors}

- [CLion](./clion.md)
- [Code::Blocks](./codeblocks.md)
- [Eclipse](./eclipse.md)
- [Emacs](./emacs.md)
- [Neovim](./neovim.md)
- [NetBeans](./netbeans.md)
- [Qt Creator](./qtcreator.md)
- [Sublime Text](./sublimetext.md)
- [Vim](./vim.md)
- [Visual Studio](./visualstudio.md)
