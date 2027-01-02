---
description: "Write a package manifest, pack and publish a package to the PlatformIO Registry, and unpublish a version."
---

# Publish packages

Publish a library, a development platform or a tool to the
[PlatformIO Registry](https://registry.piolabs.com) so that others can
install it by name. You need a [PlatformIO Account](../account/index.md).

## Manifest {#manifest}

A minimal `library.json` with metadata, dependencies and compatibility:

```javascript
{
  "name": "HelloWorld",
  "version": "1.0.0",
  "description": "A \"Hello world\" program is a computer program that outputs \"Hello World\" (or some variant) on a display device",
  "keywords": "planet, happiness, people",
  "repository":
  {
    "type": "git",
    "url": "https://github.com/username/hello-world.git"
  },
  "authors":
  [
    {
      "name": "John Smith",
      "email": "me@john-smith.com",
      "url": "https://www.john-smith/contact"
    },
    {
      "name": "Andrew Smith",
      "email": "me@andrew-smith.com",
      "url": "https://www.andrew-smith/contact",
      "maintainer": true
    }
  ],
  "license": "MIT",
  "homepage": "https://www.helloworld.org/",
  "dependencies": {
    "ownername/print": "~1.3.0"
  },
  "frameworks": "*",
  "platforms": "*"
}
```

See the [`library.json` reference](../reference/library-json/index.md) for
all fields. To check the manifest and see which files go into the package, run
[`pio pkg pack`](../reference/cli/pio-pkg/pack.md).

A development platform uses `platform.json` and a tool uses `package.json`; see
[`pio pkg pack`](../reference/cli/pio-pkg/pack.md). For the structure of a
library, see [Create a library](../core/libraries/creating.md).

## Pack {#pack}

Check the manifest and see which files go into the package with
[`pio pkg pack`](../reference/cli/pio-pkg/pack.md):

```bash
pio pkg pack
```

## Publish {#publish}

Publish the package in the current folder with
[`pio pkg publish`](../reference/cli/pio-pkg/publish.md):

```bash
pio pkg publish
```

Each published version is immutable: to publish changes, increase `version` in
the manifest and publish again. A name and version, once used, can never be
used again, even if the version is removed.

| Option | What it does |
| --- | --- |
| `--owner` | Publish under an organization instead of your account (see below) |
| `--private` | Restrict access to the package; it is not available publicly |
| `--type` | Set the package type |
| `--released-at` | Set a custom release date and time |

Private packages and `--released-at` depend on your plan: see the
[plans](https://registry.piolabs.com/pricing).
Your plan also sets the
[space for published packages](./usage-and-limits.md#space).

## Publish under an organization {#organization}

Packages that belong to an organization stay available when a member leaves.
Create the organization with [`pio org create`](../reference/cli/pio-org/create.md)
and publish with `--owner`:

```bash
pio pkg publish --owner my-org
```

In [CI](../ci/index.md), use an API token owned by the organization with the
`registry:publish` scope instead: with it, `pio pkg publish` publishes under the
organization without `--owner`. See [API tokens](../account/tokens.md).

## Unpublish {#unpublish}

Remove a version with
[`pio pkg unpublish`](../reference/cli/pio-pkg/unpublish.md):

```bash
pio pkg unpublish my-org/HelloWorld@1.0.0
```

You can remove a version only within 72 hours from the published date. Without a
version, the command removes the whole package. `--undo` puts a removed version
back.

## List your packages {#list}

[`pio access list`](../reference/cli/pio-access/list.md) lists the packages you
can access. To control who can use them, see [Access control](./access-control.md).
