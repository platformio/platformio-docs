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

"""Platform pages."""

import os
from urllib.parse import urlparse

from platformio.platform.factory import PlatformFactory

from . import core, paths
from .blocks import (
    generate_boards_by_vendor,
    generate_debug_contents,
    generate_frameworks_contents,
    generate_packages,
)
from .markdown import component_name, front_matter, import_partials, md_escape, ref
from .writer import write_doc


def generate_platform(pkg):
    owner = pkg.metadata.spec.owner
    name = pkg.metadata.name
    doc = paths.platform_doc(name)
    print("Processing platform: %s" % name)

    compatible_boards = [
        board for board in core.installed_boards() if name == board["platform"]
    ]

    p = PlatformFactory.new(name)
    assert p.repository_url.endswith(".git")
    github_url = p.repository_url[:-4]
    registry_url = paths.registry_package_url("platform", owner, name)
    partials = paths.partials_for(doc)

    lines = [
        front_matter(
            p.title,
            "The %s development platform for PlatformIO: configuration, "
            "frameworks, packages, debugging and boards." % p.title,
        )
    ]
    if partials:
        lines.append(import_partials(partials))
    lines.append("# %s" % md_escape(p.title))
    lines.append(
        "**Registry:** [%s](%s)  \n**Configuration:** %s = `%s/%s`"
        % (
            registry_url,
            registry_url,
            ref(doc, "projectconf_env_platform"),
            owner,
            name,
        )
    )
    lines.append(md_escape(p.description))
    lines.append(
        "Vendor website: [%s](%s)."
        % (urlparse(p.homepage).netloc or p.homepage, paths.campaign_url(p.homepage))
    )

    if "extra" in partials:
        lines.append("<%s />" % component_name("extra"))

    # Examples
    lines.append("## Examples")
    lines.append(
        "Example projects from the [%s platform repository](%s):"
        % (
            md_escape(p.title),
            paths.campaign_url("%s/tree/master/examples" % github_url),
        )
    )
    examples_dir = os.path.join(p.get_dir(), "examples")
    examples = []
    if os.path.isdir(examples_dir):
        for eitem in os.listdir(examples_dir):
            example_dir = os.path.join(examples_dir, eitem)
            if not os.path.isdir(example_dir) or not os.listdir(example_dir):
                continue
            url = "%s/tree/master/examples/%s" % (github_url, eitem)
            examples.append("- [%s](%s)" % (md_escape(eitem), paths.campaign_url(url)))
    if examples:
        lines.append("\n".join(examples))

    # Debugging
    if compatible_boards:
        lines.extend(
            generate_debug_contents(
                doc,
                compatible_boards,
                skip_board_columns=["Platform"],
                has_extra="debug" in partials,
            )
        )

    # Development version of dev/platform
    board = "board = ...\n" if p.is_embedded() else ""
    lines.append("## Stable and upstream versions")
    lines.append(
        "Choose between the [stable releases](%s/releases) of the %s platform and "
        "its latest upstream version with the %s option in %s."
        % (
            github_url,
            md_escape(p.title),
            ref(doc, "projectconf_env_platform"),
            ref(doc, "projectconf"),
        )
    )
    lines.append("### Stable")
    lines.append(
        "```ini\n"
        "; Latest stable version, NOT recommended\n"
        "; Pin the version as shown below\n"
        "[env:latest_stable]\n"
        "platform = {name}\n"
        "{board}\n"
        "; Specific version\n"
        "[env:custom_stable]\n"
        "platform = {name}@x.y.z\n"
        "{board}"
        "```".format(name=p.name, board=board)
    )
    lines.append("### Upstream")
    lines.append(
        "```ini\n"
        "[env:upstream_develop]\n"
        "platform = {github_url}.git\n"
        "{board}"
        "```".format(github_url=github_url, board=board)
    )

    lines.extend(generate_packages(doc, name, p.packages, p.is_embedded()))

    # Frameworks
    compatible_frameworks = [
        framework["name"]
        for framework in core.get_frameworks()
        if core.is_compat_platform_and_framework(name, framework["name"])
    ]
    lines.extend(generate_frameworks_contents(doc, compatible_frameworks))

    # Boards
    if compatible_boards:
        lines.extend(
            generate_boards_by_vendor(doc, compatible_boards, skip_columns=["Platform"])
        )

    write_doc(doc, "\n\n".join(lines))


def update_platform_docs():
    for pkg in core.installed_platforms():
        generate_platform(pkg)
