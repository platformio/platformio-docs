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

"""Generated tails of the Debugging guide and the debug probe pages."""

import os

import click

from . import core, paths
from .blocks import (
    generate_boards_table,
    generate_frameworks_contents,
    generate_platforms_contents,
)
from .markdown import md_escape
from .writer import replace_generated_tail


def update_debugging():
    tool_to_platforms = {}
    tool_to_boards = {}
    vendors = {}
    platforms = []
    frameworks = []
    for data in core.installed_boards():
        if not data.get("debug"):
            continue

        for tool in data["debug"]["tools"]:
            tool = str(tool)
            tool_to_platforms.setdefault(tool, []).append(data["platform"])
            tool_to_boards.setdefault(tool, []).append(data["id"])

        platforms.append(data["platform"])
        frameworks.extend(data["frameworks"])
        vendors.setdefault(data["vendor"], []).append(data)

    platforms = sorted(set(platforms))
    frameworks = sorted(set(frameworks))

    doc = paths.DEBUGGING_SUPPORTED_DOC
    lines = ['<a id="debugging-platforms"></a>']
    lines.extend(generate_platforms_contents(doc, platforms))
    lines.extend(generate_frameworks_contents(doc, frameworks))
    lines.append("## Boards")
    for vendor, boards in sorted(vendors.items()):
        lines.append("### %s" % md_escape(vendor))
        lines.append(generate_boards_table(doc, boards))
    replace_generated_tail(doc, lines)

    # Debug tools
    for tool, platforms in tool_to_platforms.items():
        doc = paths.debug_probe_doc(tool)
        if not os.path.isfile(os.path.join(paths.CONTENT_DIR, doc + ".md")):
            if tool in core.SKIP_DEBUG_TOOLS:
                click.secho("Skipped debug tool `%s`" % tool, fg="yellow")
            else:
                click.secho("Unknown debug tool `%s`" % tool, fg="red")
            continue
        platforms = sorted(set(platforms))

        lines = generate_platforms_contents(doc, platforms)
        tool_frameworks = []
        for platform in platforms:
            for framework in frameworks:
                if core.is_compat_platform_and_framework(platform, framework):
                    tool_frameworks.append(framework)
        lines.extend(generate_frameworks_contents(doc, tool_frameworks))
        lines.append("## Boards")
        lines.append(
            generate_boards_table(
                doc,
                [b for b in core.installed_boards() if b["id"] in tool_to_boards[tool]],
            )
        )
        replace_generated_tail(doc, lines)
