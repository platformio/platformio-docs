---
description: Sign in to your PlatformIO Account.
---

# pio account login

:::info

Changed in PlatformIO Core 6.3.0: you sign in with a web browser. The
`--username` and `--password` options were removed.

:::

Sign in to your [PlatformIO Account](../../../account/index.md).

## Usage {#usage}

```bash
pio account login
```

## Description {#description}

You sign in with a web browser. The command shows a link and a short code,
and opens the link when it can. On the page, enter the code, sign in (with your
password or with Google or GitHub) and approve. The command waits until you do;
press Ctrl+C to cancel.

Enter only a code that your own terminal shows. If someone sends you a link or
a code to approve, don't: it would sign them in to your account.

You can open the link on another device, such as your phone. Over SSH or on
Linux without a display, the command doesn't open a browser and only shows the
link.

This command needs a web browser, so it refuses to run in
[CI](../../../ci/index.md). There, set the
[`PLATFORMIO_AUTH_TOKEN`](../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable instead. Create a token with
[`pio account token create`](./token/create.md).
