# Scripts

## docspregen

Generates the Hardware pages (platforms, frameworks, boards), the tail of the
Debugging guide and the debug probe pages (after `<!-- begin_platforms -->`),
and the READMEs of the Core project examples. Never edit those pages by hand.

Run it from the repository root. It installs every development platform from
the PlatformIO Registry with Core from its `develop` branch into a temporary
directory:

```bash
uv run --directory scripts python -m docspregen
```

Options:

- `--check`: write nothing; exit with 1 and list the files that would change.
- `--core-dir DIR`: use the platforms already installed in this Core directory.
- `--examples-dir DIR`: write the examples READMEs here (default: `examples/`
  of the Core that runs the script).

Layout of `scripts/docspregen/`:

- `paths.py`: every output directory, docs link target and external host.
- `core.py`: data loaded from Core and the Registry.
- `markdown.py`, `blocks.py`: Markdown helpers and content blocks.
- `platforms.py`, `frameworks.py`, `boards.py`, `debugging.py`, `examples.py`:
  one generated page type each.
- `writer.py`: writes files, or only reports changes with `--check`.

Run the unit tests:

```bash
uv run --directory scripts pytest
```

## check-option-pages.mjs

Checks the option pages of `platformio.ini` (`[env]` and `[platformio]`) and
`library.json`: each needs a `description` in its front matter and at least
one fenced code block, the example. The group overview pages (`index.md`,
`*-options.md`) are skipped. The `build` workflow runs it; run it locally
before you push:

```bash
node scripts/check-option-pages.mjs
```
