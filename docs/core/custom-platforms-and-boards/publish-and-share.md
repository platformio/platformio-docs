---
description: "Share a development platform from a folder, a Git repository or the PlatformIO Registry, as a private or public package."
---

# Publish and share a platform

This page is for engineers who have a working
[development platform](./creating-platform.md) and want to use it in other
projects, on other computers or with other people. It describes where a platform
can live, how to put your notes and datasheets into the package, and how to
publish it in the [PlatformIO Registry](https://registry.piolabs.com).

## Choose a place {#places}

A project names the place in the
[`platform`](../../reference/platformio-ini/env/platform.md) option:

| Place | Use it for | Value of `platform` |
| --- | --- | --- |
| [Local folder](#local-folder) | Work on the platform on one computer | `symlink://../acme-platform` |
| [Git repository](#git-repository) | A team that already shares the repository | `https://github.com/acme/acme-platform.git#v1.0.0` |
| [Private package](#private-package) | A team, its CI jobs and its agents, with access control and version ranges | `acme/acme-platform@~1.0.0` |
| [Public package](#public-package) | Everyone | `acme/acme-platform@~1.0.0` |

You can start with a folder and move later. Only this line of the project
changes.

## Local folder {#local-folder}

With `symlink://`, PlatformIO Core uses the folder in place. Every change in the
platform applies to the next build:

```ini
[env:acme-one]
platform = symlink://../acme-platform
board = acme-one
```

A relative path starts at the project folder.

## Git repository {#git-repository}

1. Commit the platform with `platform.json` in the root of the repository.

2. Tag the version and push the tag:

   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```

3. Name the repository and the tag in `platformio.ini`:

   ```ini
   [env:acme-one]
   platform = https://github.com/acme/acme-platform.git#v1.0.0
   board = acme-one
   ```

`pio run` clones the repository and adds the commit to the version:

```text
Platform Manager: acme-platform@1.0.0+sha.3c4aeb7 has been installed!
```

Without a tag, a new installation gets the latest commit, so two computers can
build with different platforms.

For a private repository, use an address that Git can open on that computer, for
example `git+ssh://git@github.com/acme/acme-platform.git#v1.0.0`. Git needs to be
installed, and a CI job needs its own key.

A Git installation contains all files of the repository, also `docs/`. The rules
in the next section apply only to packages.

## Choose the files of the package {#knowledge}

A package can carry what you know about the hardware: notes on pins, clocks and
known errors in `docs/`, and complete projects in `examples/`. Write short
Markdown notes, and put the datasheet next to them. Agents read Markdown more
easily than PDF files.

:::warning

By default, PlatformIO Core leaves out the folders `doc`, `docs`, `test` and
`tests`, all PDF, Office and HTML files, and images. It prints no message about
them.

:::

This example adds two files to the platform from
[Create a platform](./creating-platform.md#build-a-small-platform):
`docs/clocks.md` and `docs/acme-one-schematic.pdf`. It also has a `README.md` and
a project in `examples/blink/`.

1. Pack the platform in its folder. This publishes nothing:

   ```bash
   pio pkg pack
   ```

   ```text
   Wrote a tarball to ".../acme-platform/acme-platform-1.0.0.tar.gz"
   ```

2. List the files in the package:

   ```bash
   tar tzf acme-platform-1.0.0.tar.gz
   ```

   Both files from `docs/` are missing:

   ```text
   README.md
   boards/acme-one.json
   builder/main.py
   examples/blink/platformio.ini
   examples/blink/src/main.c
   ldscripts/stm32f103c8.ld
   platform.json
   ```

3. Add an `export` field to `platform.json`. Name every folder that the package
   needs:

   ```json
   "export": {
     "include": ["boards", "builder", "ldscripts", "docs", "examples"]
   }
   ```

4. Pack the platform again and list the files:

   ```bash
   pio pkg pack
   tar tzf acme-platform-1.0.0.tar.gz
   ```

   ```text
   README.md
   boards/acme-one.json
   builder/main.py
   docs/acme-one-schematic.pdf
   docs/clocks.md
   examples/blink/platformio.ini
   examples/blink/src/main.c
   ldscripts/stm32f103c8.ld
   platform.json
   ```

Check the list before you publish:

- `include` replaces the default list. If the platform has `platform.py` or
  `misc/`, add them too. A missing entry gives no message. Only `platform.json`,
  `README.md` and `LICENSE` are always in the package.
- Do not use `"include": ["*"]`. An `export` field also switches off the rules
  from `.gitignore`, so `*` adds files that you ignore in Git, such as keys and
  local settings.
- Do not name only one folder. With `"include": ["docs"]`, `docs/` becomes the root
  of the package and the rest of the platform is left out.
- Publish only documents that you may share. A datasheet often belongs to the chip
  vendor, and a private package does not change its license.

## Test the package {#test-the-package}

Build a project with the packed file before you publish it. This finds files
that are missing in the package:

```ini
[env:acme-one]
platform = file://../acme-platform/acme-platform-1.0.0.tar.gz
board = acme-one
```

```text
Platform Manager: acme-platform@1.0.0 has been installed!
...
PLATFORM: Acme Platform (1.0.0) > Acme One
...
========================= [SUCCESS] Took 0.59 seconds =========================
```

## Publish a private package {#private-package}

Only you and the users and teams with access can see a private package. You need
a [PlatformIO Account](../../account/index.md) and a [plan](#plans) with private
platforms.

1. Sign in:

   ```bash
   pio account login
   ```

2. Publish the platform in its folder. `--owner` is your username or your
   [organization](../../account/organizations.md):

   ```bash
   pio pkg publish --owner acme --private
   ```

   :::warning

   Without `--private`, the package is public.

   :::

3. Check the owner, the name and the version, and confirm:

   ```text
   Preparing a package...
   Type:     platform
   Owner:    acme
   Name:     acme-platform
   Version:  1.0.0
   Size:     2.14KB
   Are you sure you want to publish the platform acme/acme-platform@1.0.0 to the registry?
    [y/N]:
   ```

   The registry processes the package and sends you an email.

4. Give your team access with
   [`pio access grant`](../../reference/cli/pio-access/grant.md). See
   [Access control](../../registry/access-control.md#example) for an example with
   an organization and a team.

5. Use the platform in a project:

   ```ini
   [env:acme-one]
   platform = acme/acme-platform@~1.0.0
   board = acme-one
   ```

Everyone who installs the platform signs in to an account with access. A CI job
uses an [API token](../../account/tokens.md) with the `registry:read` scope.

### Let an agent publish {#agents}

An AI agent may publish a private platform for you. Approve the first version
yourself, and check three things:

- The command contains `--private`.
- The list of files contains no keys or passwords.
- You may share every document in the package.

A token with the `registry:publish` scope can publish public packages too. It
does not protect you from a missing `--private`.

## Publish a public package {#public-package}

A public platform is visible to everyone. Only a person publishes one: an agent
can prepare the package, but you check it and run the command.

1. Fill in `description`, `license`, `homepage` and `repository` in
   `platform.json`, and write a `README.md`.

2. Publish the platform in its folder:

   ```bash
   pio pkg publish --owner acme
   ```

3. Check the summary and confirm. The registry processes the package and sends
   you an email.

## Plans for platforms {#plans}

| | Free | Pro | Team | Business |
| --- | --- | --- | --- | --- |
| Private, for your own work | – | ✓ | ✓ | ✓ |
| Public, for the community | – | ✓ | ✓ | ✓ |
| For customers of your chips or boards | – | – | – | ✓ |

Your own work includes products that you sell. See the
[plans](https://piolabs.com/pricing/). A local folder and a Git repository need no
plan.

## Publish a new version {#new-version}

A published version never changes. To publish a fix, increase `version` in
`platform.json` and publish again, with `--private` for a private platform.
Projects with `@~1.0.0` accept `1.0.1`, but not `1.1.0`. See
[version requirements](../../reference/cli/pio-pkg/install.md#cmd-pkg-install-requirements).

To remove a version within 72 hours, use
[`pio pkg unpublish`](../../reference/cli/pio-pkg/unpublish.md). You cannot use
its number again.
