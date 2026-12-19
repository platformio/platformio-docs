---
description: The PlatformIO debug options of platformio.ini and what each one changes.
---

# Configuration {#configuration}

Most projects need only `debug_tool`. To change how a session starts, use the
[debug options](../reference/platformio-ini/env/debug-options.md):

| Option | Purpose |
| --- | --- |
| [`debug_tool`](../reference/platformio-ini/env/debug-tool.md) | The debug probe or simulator |
| [`debug_build_flags`](../reference/platformio-ini/env/debug-build-flags.md) | Compiler flags of the [debug build](../core/projects/build-configurations.md) |
| [`debug_init_break`](../reference/platformio-ini/env/debug-init-break.md) | Where the session stops first |
| [`debug_init_cmds`](../reference/platformio-ini/env/debug-init-cmds.md) | GDB commands that initialize the session |
| [`debug_extra_cmds`](../reference/platformio-ini/env/debug-extra-cmds.md) | Additional GDB commands |
| [`debug_load_cmds`](../reference/platformio-ini/env/debug-load-cmds.md) | GDB commands that load the firmware |
| [`debug_load_mode`](../reference/platformio-ini/env/debug-load-mode.md) | When to load the firmware |
| [`debug_server`](../reference/platformio-ini/env/debug-server.md) | A custom debug server |
| [`debug_port`](../reference/platformio-ini/env/debug-port.md) | The port of the debug server or probe |
| [`debug_speed`](../reference/platformio-ini/env/debug-speed.md) | The debug adapter speed |
| [`debug_svd_path`](../reference/platformio-ini/env/debug-svd-path.md) | The SVD file for peripheral registers |
| [`debug_server_ready_pattern`](../reference/platformio-ini/env/debug-server-ready-pattern.md) | When the debug server is ready |
| [`debug_test`](../reference/platformio-ini/env/debug-test.md) | A unit test to debug |
