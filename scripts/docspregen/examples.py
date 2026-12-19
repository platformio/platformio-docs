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

"""README files of the project examples in the Core repository."""

import os

from platformio.platform.factory import PlatformFactory

from . import core, paths
from .writer import write_file

PLATFORM_README_TPL = """
# {title}: development platform for [PlatformIO]({docs_site_url})

{description}

* [Registry]({registry_url}) (the platform's page in PlatformIO Registry)
* [Documentation]({docs_url}) (advanced usage, packages, boards, frameworks, etc.)

# Examples

{examples}
"""

FRAMEWORK_README_TPL = """
# {title}: framework for [PlatformIO]({docs_site_url})

{description}

* [Documentation]({docs_url})

# Examples

{examples}
"""

ROOT_README_TPL = """# PlatformIO Project Examples

- [Development platforms](#development-platforms):
  - [Embedded](#embedded)
  - [Desktop](#desktop)
- [Frameworks](#frameworks)

## Development platforms

### Embedded

%s

### Desktop

%s

## Frameworks

%s
"""


def update_project_examples(examples_dir):
    framework_examples_md_lines = {}
    embedded = []
    desktop = []

    for pkg in core.installed_platforms():
        p = PlatformFactory.new(pkg)
        github_url = p.repository_url[:-4]

        # Platform README
        platform_examples_dir = os.path.join(p.get_dir(), "examples")
        examples_md_lines = []
        if os.path.isdir(platform_examples_dir):
            for item in sorted(os.listdir(platform_examples_dir)):
                example_dir = os.path.join(platform_examples_dir, item)
                if not os.path.isdir(example_dir) or not os.listdir(example_dir):
                    continue
                url = "%s/tree/master/examples/%s" % (github_url, item)
                examples_md_lines.append("* [%s](%s)" % (item, url))

        write_file(
            os.path.join(examples_dir, "platforms", p.name, "README.md"),
            PLATFORM_README_TPL.format(
                docs_site_url=paths.DOCS_SITE_URL,
                registry_url=paths.registry_package_url(
                    "platform", "platformio", p.name
                ),
                docs_url=paths.docs_site_platform_url(p.name),
                title=p.title,
                description=p.description,
                examples="\n".join(examples_md_lines),
            ),
        )

        # Framework README
        for framework in core.get_frameworks():
            if not core.is_compat_platform_and_framework(p.name, framework["name"]):
                continue
            if framework["name"] not in framework_examples_md_lines:
                framework_examples_md_lines[framework["name"]] = []
            lines = []
            lines.append("- [%s](%s)" % (p.title, github_url))
            lines.extend("  %s" % line for line in examples_md_lines)
            lines.append("")
            framework_examples_md_lines[framework["name"]].extend(lines)

        # Root README
        line = "* [%s](%s)" % (p.title, "%s/tree/master/examples" % github_url)
        if p.is_embedded():
            embedded.append(line)
        else:
            desktop.append(line)

    # Frameworks
    frameworks = []
    for framework in core.get_frameworks():
        if framework["name"] not in framework_examples_md_lines:
            continue
        write_file(
            os.path.join(examples_dir, "frameworks", framework["name"], "README.md"),
            FRAMEWORK_README_TPL.format(
                docs_site_url=paths.DOCS_SITE_URL,
                docs_url=paths.docs_site_framework_url(framework["name"]),
                title=framework["title"],
                description=framework["description"],
                examples="\n".join(framework_examples_md_lines[framework["name"]]),
            ),
        )
        url = paths.campaign_url(
            paths.docs_site_framework_url(framework["name"]) + "#examples",
            source="github",
            medium="examples",
        )
        frameworks.append("* [%s](%s)" % (framework["title"], url))

    write_file(
        os.path.join(examples_dir, "README.md"),
        ROOT_README_TPL
        % ("\n".join(embedded), "\n".join(desktop), "\n".join(frameworks)),
    )
