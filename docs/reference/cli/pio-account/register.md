---
description: Create a PlatformIO Account.
---

# pio account register

:::info

Changed in PlatformIO Core 6.3.0: you create the account in a web browser. The
options for the account details were removed.

:::

Create a [PlatformIO Account](../../../account/index.md).

## Usage {#usage}

```bash
pio account register
```

## Description {#description}

You create the account in a web browser, the same way as
[`pio account login`](./login.md): the command shows a link and a short code.
On the page, enter the code, choose **Register**, fill in your details and
confirm your email address. When you are done, the command signs you in.

The link stays valid for 10 minutes. If it expires, the account is still
created: sign in with [`pio account login`](./login.md).

This command needs a web browser, so it refuses to run in
[CI](../../../ci/index.md). There, set the
[`PLATFORMIO_AUTH_TOKEN`](../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable instead.
