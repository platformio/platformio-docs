# Copyright (c) 2014-present PlatformIO <contact@piolabs.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Generates the Hardware pages of the PlatformIO Docs (Docusaurus Markdown).

Run it with ``uv run --directory scripts python -m docspregen`` (see ``README.md``).

Writes platforms, frameworks and boards pages to ``docs/hardware/``, refreshes
the generated tail (after ``<!-- begin_platforms -->``) of the Debugging guide
and the debug probe pages, and writes the READMEs of the Core project examples.
"""

import os
import sys
import tempfile

import click

from . import core, paths, writer
from .boards import update_boards
from .debugging import update_debugging
from .examples import update_project_examples
from .frameworks import update_framework_docs
from .platforms import update_platform_docs


@click.command()
@click.option(
    "--check",
    is_flag=True,
    help="Write nothing; exit with 1 when a generated file would change.",
)
@click.option(
    "--examples-dir",
    type=click.Path(file_okay=False),
    help="Where to write the project examples READMEs "
    "(default: `examples/` of the installed Core).",
)
@click.option(
    "--core-dir",
    type=click.Path(exists=True, file_okay=False),
    help="Use the platforms already installed in this PlatformIO Core directory "
    "instead of installing them into a temporary one.",
)
def main(check, examples_dir, core_dir):
    writer.configure(check=check)
    with tempfile.TemporaryDirectory() as tmp_dir:
        if core_dir:
            os.environ["PLATFORMIO_CORE_DIR"] = core_dir
        else:
            print("Core directory: %s" % tmp_dir)
            os.environ["PLATFORMIO_CORE_DIR"] = tmp_dir
            core.install_platforms()
        update_platform_docs()
        update_framework_docs()
        update_boards()
        update_debugging()
        update_project_examples(examples_dir or paths.default_examples_dir())

    changed = writer.changed_paths()
    if check and changed:
        for path in changed:
            click.secho("Would change: %s" % path, fg="red")
        click.secho(
            "%d generated file(s) are out of date. Run the generator." % len(changed),
            fg="red",
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
