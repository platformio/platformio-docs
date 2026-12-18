---
description: "Download limits of the PlatformIO Registry by caller, what happens when you reach a limit, and how to get higher limits."
---

# Usage and limits

The [PlatformIO Registry](./index.md) limits how many packages one caller can
download in a period.

## Download limits {#limits}

The registry counts downloads per IP address for anonymous callers, and per
account for signed-in callers.

| Caller | Counted per | 10 minutes | 24 hours |
| --- | --- | --- | --- |
| Anonymous | IP address | 100 downloads, then blocked for 1 hour | 1,000 downloads, then blocked for 24 hours |
| Signed in, free plan | Account | 500 downloads, then blocked for 1 hour | 5,000 downloads, then blocked for 24 hours |
| Paid plan | Account | The plan's multiple of the anonymous limit | The plan's multiple of the anonymous limit |

For the plans, see [PlatformIO Registry plans](https://registry.platformio.org/pricing).

## What counts as a download {#what-counts}

One download is one package file, the archive of a version, that the registry
serves. Searching, package information and version lookups are not counted, and
neither is a request for a file that doesn't exist.

## When you reach a limit {#limit-reached}

The registry answers with HTTP status `429 Too Many Requests` and a message.
PlatformIO Core shows the message and stops the command. It does not retry. The
response has no `Retry-After` header: wait for the time in the message. For
longer blocks the message gives the time in hours.

For anonymous callers:

```text
Download limit exceeded. Try again in ~N minutes, or sign in with `pio account login` or set PLATFORMIO_AUTH_TOKEN for higher limits: https://docs.piolabs.com/registry/usage-and-limits
```

For signed-in callers:

```text
Download limit exceeded for your account. Try again in ~N minutes: https://docs.piolabs.com/registry/usage-and-limits
```

## Get higher limits {#higher-limits}

- Sign in with [`pio account login`](../reference/cli/pio-account/login.md).
  Signed-in callers have higher limits than anonymous callers.
- Where you can't sign in, such as in [CI](../ci/index.md), set the
  [`PLATFORMIO_AUTH_TOKEN`](../reference/environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN)
  environment variable to an [API token](../account/tokens.md). Without a
  token, all jobs that share an IP address share its limit.
- Choose a plan with higher limits: see the [plans](https://registry.platformio.org/pricing).
