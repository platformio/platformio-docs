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

"""Framework pages."""

from platformio.platform.factory import PlatformFactory

from . import core, paths
from .blocks import (
    generate_boards_by_vendor,
    generate_debug_contents,
    generate_platforms_contents,
)
from .markdown import component_name, front_matter, import_partials, md_escape, ref
from .writer import write_doc


def generate_framework(type_, framework):
    print("Processing framework: %s" % type_)
    doc = paths.framework_doc(type_)

    compatible_platforms = [
        pkg
        for pkg in core.installed_platforms()
        if core.is_compat_platform_and_framework(pkg.metadata.name, type_)
    ]
    compatible_boards = [
        board for board in core.installed_boards() if type_ in board["frameworks"]
    ]
    partials = paths.partials_for(doc)

    lines = [
        front_matter(
            framework["title"],
            "The %s framework in PlatformIO: configuration, platforms, debugging "
            "and boards." % framework["title"],
        )
    ]
    if partials:
        lines.append(import_partials(partials))
    lines.append("# %s" % md_escape(framework["title"]))
    lines.append(
        "**Configuration:** %s = `%s`" % (ref(doc, "projectconf_env_framework"), type_)
    )
    lines.append(md_escape(framework["description"]))

    if "extra" in partials:
        lines.append("<%s />" % component_name("extra"))

    if compatible_platforms:
        lines.extend(
            generate_platforms_contents(
                doc, [pkg.metadata.name for pkg in compatible_platforms]
            )
        )
        lines.append("## Examples")
        examples = []
        for pkg in compatible_platforms:
            p = PlatformFactory.new(pkg)
            examples.append(
                "- [%s for %s](%s)"
                % (
                    md_escape(framework["title"]),
                    md_escape(p.title),
                    paths.campaign_url(
                        "%s/tree/master/examples" % p.repository_url[:-4]
                    ),
                )
            )
        lines.append("\n".join(examples))

    if compatible_boards:
        lines.extend(
            generate_debug_contents(
                doc, compatible_boards, has_extra="debug" in partials
            )
        )
        lines.extend(generate_boards_by_vendor(doc, compatible_boards))

    write_doc(doc, "\n\n".join(lines))


def update_framework_docs():
    for framework in core.get_frameworks():
        generate_framework(framework["name"], framework)
