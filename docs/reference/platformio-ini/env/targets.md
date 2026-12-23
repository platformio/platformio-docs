---
description: "Project targets that pio run processes when you give no --target (platformio.ini option targets)."
---

# `targets`

- **Type:** String
- **Multiple values:** Yes

The [project targets](../../cli/pio-run.md#cmdoption-pio-run-list-targets)
that [`pio run`](../../cli/pio-run.md) processes for this environment when the
command has no `--target` option. Targets run in the order you list them.
Separate them with `, ` (a comma and a space) or put one per line.

With no `targets`, `pio run` only builds the firmware. A
[`pio run --target`](../../cli/pio-run.md#cmdoption-pio-run-t) option on the
command line replaces this list.

Run `pio run --list-targets -e <env>` to see the targets of an environment;
they depend on its development platform.

## Example

Build, upload and open the [serial monitor](../../cli/pio-device/monitor.md)
with a plain `pio run`:

```ini
[env:uno]
platform = atmelavr
board = uno
framework = arduino
targets = upload, monitor
```

The same targets for one run, without the option:

```bash
pio run -e uno -t upload -t monitor
```

:::tip

A target that changes a device, such as `upload` or `uploadfs`, then runs on
every `pio run`, also in CI. Keep such a list in an environment you use at
your desk, or in a [local configuration file](../platformio/extra-configs.md)
that stays out of Git.

:::
