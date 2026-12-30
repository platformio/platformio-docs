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

"""Markdown helpers shared by the page renderers."""

import json
import os
import re

from . import paths


def link(from_doc, to_doc, text, anchor=None):
    to_doc, _, inline_anchor = to_doc.partition("#")
    anchor = anchor or inline_anchor
    url = os.path.relpath(paths.doc_file(to_doc), os.path.dirname(from_doc) or ".")
    if not url.startswith("."):
        url = "./" + url
    if anchor:
        url += "#" + anchor
    return "[%s](%s)" % (md_escape(text), url)


def ref(from_doc, key):
    doc, text = paths.DOC_REFS[key]
    return link(from_doc, doc, text)


def md_escape(text, table=False):
    text = str(text or "").strip()
    text = text.replace("\\", "\\\\")
    for char in "`*[]<{}~":
        text = text.replace(char, "\\" + char)
    text = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", text)
    text = " ".join(text.split())
    if table:
        text = text.replace("|", "\\|")
    return text


def md_table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |"]
    lines.append("|" + "|".join(["---"] * len(headers)) + "|")
    for row in rows:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def front_matter(title, description=None, **extra):
    data = {"title": title, "custom_edit_url": paths.EDIT_URL}
    if description:
        data["description"] = description
    data.update(extra)
    lines = ["---"]
    for key, value in data.items():
        lines.append("%s: %s" % (key, json.dumps(value)))
    lines.append("---")
    return "\n".join(lines)


def import_partials(partials):
    lines = []
    for kind, partial in sorted(partials.items()):
        lines.append("import %s from './%s';" % (component_name(kind), partial))
    return "\n".join(lines)


def component_name(kind):
    return {"extra": "Extra", "debug": "DebugExtra"}[kind]
