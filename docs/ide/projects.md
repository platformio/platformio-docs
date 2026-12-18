---
description: "Project tasks, custom tasks and multi-project workspaces in PlatformIO IDE."
---

# Projects

Build, upload and test a project from the PlatformIO IDE project tasks, and work with several projects at once.

## Project tasks {#project-tasks}

### Task explorer {#task-explorer}

PlatformIO provides access to "Project Task" where you can control the build process of the environments declared in [`platformio.ini`](../reference/platformio-ini/index.md). Project Task Explorer is located in the VSCode Activity Bar under the branded PlatformIO icon. You can also access it via "VSCode Menu > Open View... > PlatformIO".

:::tip

Note that you can drag/move "Project Task" into to the another view within VSCode, such as "Explorer".

:::

![](./img/platformio-ide-vscode-task-explorer.png)

### Task Runner {#task-runner}

PlatformIO IDE provides built-in tasks through the menu `Terminal > Run Task...` (Build, Upload, Clean, Monitor, etc) and custom tasks per [`platformio.ini`](../reference/platformio-ini/index.md) environment (`[env:***]`). The default behavior is to use Terminal Panels for presentation, one panel dedicated to each unique task.

The PlatformIO IDE provides its own Problems Matcher named `$platformio`. You can use it later if you decide to change base task settings.

You can override existing tasks with your own presentation options. For example, let's configure PlatformIO Task Runner to use a NEW Terminal panel for each "Build" command:

1. The menu item `Terminal > Run Task...` opens up a list of VSCode tasks for PlatformIO. In the line `PlatformIO: Build`, press the gear icon on the far right side of the list. This creates or opens the file `.vscode/tasks.json` with some template code.
2. Replace the template in `tasks.json` with this code

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "type": "PlatformIO",
            "task": "Monitor",
            "problemMatcher": [
                "$platformio"
            ],
            "presentation": {
                "panel": "new"
            }
        }
    ]
}
```

See more options in the [official VSCode documentation](https://code.visualstudio.com/docs/editor/tasks#_output-behavior).

<a id="ide-vscode-custom-task"></a>

### Custom tasks {#custom-tasks}

Please declare [Custom Targets](../core/scripting/custom-targets.md) and refresh Task Explorer:

![](./img/platformio-ide-vscode-task-explorer-refresh.png)

## Multi-project workspaces {#multi-project-workspaces}

You can work with multiple project folders in Visual Studio Code with multi-root workspaces. This can be very helpful when you are working on several related projects at the same time. Read more in the documentation [Multi-root Workspaces](https://code.visualstudio.com/docs/editor/multi-root-workspaces).
