---
description: "Debug a project in Visual Studio Code with PlatformIO IDE: configurations, variable format and watchpoints."
---

# Debugging {#debugging}

Debugging in VSCode works in combination with [Debugging](../debugging/index.md).

VSCode has a separate activity view named "Debug" (accessed by the bug icon on the left toolbar). [Debugging](../debugging/index.md) extends it with more advanced debugging instruments and features:

- Local, Global, and Static Variable Explorer
- Conditional Breakpoints
- Expressions and Watchpoints
- Generic Registers
- Peripheral Registers
- Memory Viewer
- Disassembly
- Multi-thread support
- A hot restart of an active debugging session.

There are two pre-configured debugging configurations:

<dl>

<dt>

PIO Debug

</dt>

<dd>

**Default configuration**. PlatformIO runs the **Pre-Debug** task and builds the project using [Debug Configuration](../core/projects/build-configurations.md). Also, it checks for project changes.

</dd>

<dt>

PIO Debug (skip Pre-Debug)

</dt>

<dd>

PlatformIO skips the **Pre-Debug** stage and DOES NOT build or check the project for changes. If you do changes in project source files, they will not be reflected in debug sessions until you switch back to the "PIO Debug" configuration or manually run the "Pre-Debug" task.

This configuration is very useful for quick debug session. It is super fast by skipping several checks, letting you control project changes manually.

</dd>

</dl>

:::note

Note that [Debugging](../debugging/index.md) will use the first declared build environment in [`platformio.ini`](../reference/platformio-ini/index.md) if the [default_envs](../reference/platformio-ini/platformio/default-envs.md) option is not specified.

:::

![](./img/platformio-ide-vscode-debug.png)

## Variable format {#variable-format}

Currently, VSCode does not provide an UI or API to change the variable format. See the related [VSCode Issue #28025](https://github.com/Microsoft/vscode/issues/28025).

A temporary solution is to set the default numerical base in which the debugger displays numeric output in the Debug Console. (The Debug Console is visible during active debugging sessions). For example, to show variables in hexadecimal format, copy the code below and paste it into "Debug Console":

```text
set output-radix 16
```

Possible values, listed in decimal base, are: 8, 10, 16.

## Watchpoints {#watchpoints}

Read [GDB: Setting Watchpoints](https://sourceware.org/gdb/download/onlinedocs/gdb/Set-Watchpoints.html) first.

Currently, VSCode does not provide an API to change the value format of watchpoints. You can manually cast watchpoint expressions to display the value as specific pointer types:

- `$pc`, default decimal integer format
- `*0x10012000`, an address, default decimal integer format
- `(void*)$pc`, $pc register, hexadecimal format
- `*(void**)0x10012000`, an address, hexadecimal format
