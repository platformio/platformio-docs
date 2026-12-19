---
description: Update the profile of your PlatformIO Account.
---

# pio account update

:::info

Changed in PlatformIO Core 6.3.0: you update the profile in a web browser. The
options for the new values and the current password were removed, except
`--email`.

:::

Update the profile or the email address of your [PlatformIO Account](../../../account/index.md).

## Usage {#usage}

```bash
pio account update [OPTIONS]
```

## Description {#description}

The command opens PlatformIO Account's profile page in your web browser, where
you change your username, first name and last name. When you finish there, the
browser returns to the command, and the command shows your updated account.
Press Ctrl+C to stop waiting; the command then says that it stopped waiting
and that the change is in effect if you finished on the page. The same happens
if the browser doesn't come back within ten minutes.

This command needs a web browser, so it refuses to run in
[CI](../../../ci/index.md). There, set the
[`PLATFORMIO_AUTH_TOKEN`](../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable instead.

## Options {#options}

<a id="cmdoption-pio-account-register-email"></a>

### `--email` {#cmdoption-pio-account-update-email}

Open the page that changes your email address instead. PlatformIO sends a
confirmation link to the new address, and the address changes when you open
that link. The command doesn't wait for the browser: it shows the page's
address, tells you to open the emailed link and exits. Run `pio account show`
afterwards to see the new address.
