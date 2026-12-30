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

"""Writes generated files, or only reports what would change (``--check``)."""

import os

import click

from . import paths

_state = {"check": False, "changed": []}


def configure(check=False):
    _state["check"] = check
    _state["changed"] = []


def changed_paths():
    return list(_state["changed"])


def _read(path):
    with open(path, encoding="utf-8") as fp:
        return fp.read()


def write_file(path, content):
    """Writes the file, or records it as changed in the check mode."""
    if os.path.isfile(path) and _read(path) == content:
        return
    _state["changed"].append(path)
    if _state["check"]:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fp:
        fp.write(content)


def remove_file(path):
    _state["changed"].append(path)
    if not _state["check"]:
        os.remove(path)


def write_doc(doc, content):
    path = os.path.join(paths.CONTENT_DIR, paths.doc_file(doc))
    # Drop a stale page with the other extension (".md" <-> ".mdx")
    for ext in (".md", ".mdx"):
        other = os.path.join(paths.CONTENT_DIR, doc + ext)
        if other != path and os.path.isfile(other):
            remove_file(other)
    write_file(path, content.rstrip() + "\n")


def replace_generated_tail(doc, lines):
    path = os.path.join(paths.CONTENT_DIR, paths.doc_file(doc))
    content = _read(path)
    if paths.GENERATED_MARKER not in content:
        raise click.ClickException(
            "%s has no %s marker" % (path, paths.GENERATED_MARKER)
        )
    head = content[
        : content.index(paths.GENERATED_MARKER) + len(paths.GENERATED_MARKER)
    ]
    write_file(path, head + "\n\n" + "\n\n".join(lines).rstrip() + "\n")
