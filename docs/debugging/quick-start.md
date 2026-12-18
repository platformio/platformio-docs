---
description: Connect a debug probe and start a PlatformIO debug session from PlatformIO IDE for VS Code or the command line.
---

# Start debugging {#start-debugging}

1. If the board has no on-board debug probe, connect an external one and set
   it with [`debug_tool`](../reference/platformio-ini/env/debug-tool.md):

   ```ini
   [env:myenv]
   platform = ...
   board = ...
   debug_tool = jlink
   ```

   The boards and their compatible probes are listed [in the list of supported boards](./supported.md#debugging-platforms)
   and on each [board](/hardware/boards) page.

2. Start a debug session:

   - in [PlatformIO IDE](../ide/index.md): **Run** >
     **Start Debugging**, or <kbd>F5</kbd>;
   - from the command line: [`pio debug --interface gdb`](../reference/cli/pio-debug.md).

PlatformIO builds the project in the [debug configuration](../core/projects/build-configurations.md),
uploads it, starts the debug server and stops at the first line of `main()`.

[![Debugging in PlatformIO IDE for VS Code](./img/platformio-ide-vscode.png)](../ide/index.md)

[PlatformIO IDE](../ide/debugging.md) provides the most complete debugging
experience: local, global and static variables; conditional breakpoints;
expressions and watchpoints; CPU and peripheral registers; a memory viewer;
disassembly; multi-thread (RTOS) support; and restarting a session without
rebuilding.
