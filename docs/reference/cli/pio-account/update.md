---
description: Update the profile of your PlatformIO Account.
---

# pio account update

Update the profile or the email address of your [PlatformIO Account](../../../get-started/platformio-account.md).

## Usage {#usage}

```bash
pio account update [OPTIONS]
```

## Description {#description}

The command opens PlatformIO Account's profile page in your web browser, where
you change your username, first name and last name. When you finish there, the
browser returns to the command, and the command shows your updated account.
Press Ctrl+C to stop waiting.

This command needs a web browser, so it refuses to run in
[CI](../../../guides/ci/index.md). There, set the
[`PLATFORMIO_AUTH_TOKEN`](../../environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
environment variable instead.

Earlier versions of PlatformIO Core took the new values and the current
password as options. They were removed in 6.3.0.

## Options {#options}

<a id="cmdoption-pio-account-register-email"></a>

### `--email` {#cmdoption-pio-account-update-email}

Open the page that changes your email address instead. PlatformIO may send a
confirmation link to the new address.
