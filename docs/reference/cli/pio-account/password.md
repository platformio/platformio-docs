---
description: Set or change the password of your PlatformIO Account.
---

# pio account password

:::info

Changed in PlatformIO Core 6.3.0: you set the password in a web browser. The
`--old-password` and `--new-password` options were removed.

:::

Set or change the password of your [PlatformIO Account](../../../account/index.md).

## Usage {#usage}

```bash
pio account password
```

## Description {#description}

The command opens PlatformIO Account's page for a new password in your web
browser. When you finish there, the browser returns to the command and it
reports the result. Press Ctrl+C to stop waiting; the command then says that
it stopped waiting and that the change is in effect if you finished on the
page. The same happens if the browser doesn't come back within ten minutes.

If you signed up with Google or GitHub, this sets your first password.

If you open the page on another machine, the change still takes effect, but
the command can't hear back from the browser.

This command needs a web browser, so it refuses to run in
[CI](../../../ci/index.md). There, set the
[`PLATFORMIO_AUTH_TOKEN`](../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable instead.
