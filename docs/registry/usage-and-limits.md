---
description: "Why the PlatformIO Registry has limits, how many downloads and how much space each plan includes, what happens at a limit, and how to stay below it."
---

# Usage and limits

This page lists the limits of the [PlatformIO Registry](./index.md) on
downloads and on published packages, and explains how to stay below them.

## Why there are limits {#why}

The registry serves compilers, frameworks and libraries to everyone, with or
without an account. Every download uses servers and network traffic that all
users share.

Most people download a package once and then build from their own copy. A small
number of automated callers request the same files again and again, up to
thousands of times a day. This abuse takes capacity from everyone else and makes
downloads slower and less reliable.

The limits stop that kind of traffic and keep the registry fast and available
for the community. They are set well above what a developer usually needs in a
day. They apply only to the registry: building, uploading, testing and debugging
have no limits.

## Limits by plan {#limits}

| | Without an account | Free | Pro | Team | Business |
| --- | --- | --- | --- | --- | --- |
| Counted per | IP address | Account | Account | User | Contract |
| [Downloads per day](#what-counts) | 100 | 500 | 10,000 | 10,000 per user | By contract |
| [Fast CDN](#cdn), fair use per day | Not included | Not included | 50 GB | 50 GB per user | By contract |
| [Space](#space) for published packages | Not included | 200 MB | 2 GB | 5 GB | By contract |

The download numbers are a guaranteed minimum: the registry may allow more, but
never less. A day starts at 00:00 UTC.

For prices and what else a plan includes, see
[PlatformIO plans](https://piolabs.com/pricing/). Free, Pro and Team cover your
own development. A commercial service that downloads packages for its own users
needs the Business plan.

:::info

The download limits for callers without an account and for the Free plan are
introduced in steps after the release of PlatformIO Core 7.0.0. Until the last
step, the registry allows more downloads than the table shows. We announce the
last step at least 30 days before it.

:::

## What counts as a download {#what-counts}

One download is one package file that the registry serves: a toolchain or
another tool, a framework, a development platform, a library, or a new version
of one of them.

These do not count as downloads:

- Builds, uploads, tests and debugging.
- Packages that are already installed or in the
  [download cache](../reference/platformio-ini/platformio/cache-dir.md).
  PlatformIO Core keeps a downloaded file for 30 days after its last use.
- Searching, package information and version lookups.
- Requests for a file that doesn't exist.

PlatformIO Core 7.0.0 and later count downloads of public packages for the
account that is signed in. Earlier versions don't send the account with these
downloads, so they count for the IP address even when you are signed in.

## Fast CDN {#cdn}

Pro, Team and Business accounts download packages from a faster content delivery
network (CDN). Above its daily fair use, downloads continue from the standard
mirrors. They are not blocked.

GitHub-hosted runners download public packages from a mirror on GitHub, on every
plan.

## Space for published packages {#space}

The space covers everything that an account publishes: all versions of its
public and private packages. Versions that are already published stay available
when an account is above its space.

On the Free plan, a public development platform uses the toolchains and tools
that are already in the registry. To publish your own, you need the Pro plan or
higher. See [Publish packages](./publish.md).

## When you reach the download limit {#limit-reached}

Downloads are blocked until the next day starts at 00:00 UTC. Packages that you
already have keep working, so you can still build your projects.

The registry answers with HTTP status `429 Too Many Requests` and a message that
says how long to wait. PlatformIO Core shows the message and stops the command.
It does not retry. The response has no `Retry-After` header.

For callers without an account:

```text
Download limit exceeded. Try again in ~N hours, or sign in with `pio account login` or set PLATFORMIO_AUTH_TOKEN for higher limits: https://docs.piolabs.com/registry/usage-and-limits
```

For signed-in callers:

```text
Download limit exceeded for your account. Try again in ~N hours: https://docs.piolabs.com/registry/usage-and-limits
```

Without an account, many downloads within a few minutes can also cause a
shorter block. The message gives the time to wait.

## Stay below the limit {#higher-limits}

### On your computer {#computer}

Update to PlatformIO Core 7.0.0 or later and sign in with
[`pio account login`](../reference/cli/pio-account/login.md). The Free plan has a
higher limit than callers without an account, and you no longer share the limit
of your IP address with other people in your network.

### In CI {#ci}

1. Keep the download cache between jobs, so that only new packages are
   downloaded. See the examples for
   [GitHub Actions](../ci/github-actions.md#using-cmd-run-command) and
   [GitLab CI/CD](../ci/gitlab.md).
2. Create an [API token](../account/tokens.md) with the `registry:read` scope:

   ```bash
   pio account token create --name ci --scope registry:read
   ```

3. Store the token as a secret of your CI service and expose it to the job as
   [`PLATFORMIO_AUTH_TOKEN`](../reference/environment-variables.md#envvar-PLATFORMIO_AUTH_TOKEN).
   The downloads then count for your account. Without a token, all jobs that
   share an IP address share its limit.

Containers and hosted development environments work the same way: keep the cache
in a volume and set the token.

### In a class or workshop {#classes}

People in one room usually share one IP address and its limit. Ask everyone to
create a free account and sign in before the class.

### When you need more {#more}

Choose a [plan](https://piolabs.com/pricing/) with higher limits. For limits
above Team, or for a service built on PlatformIO, write to
[contact@piolabs.com](mailto:contact@piolabs.com).
