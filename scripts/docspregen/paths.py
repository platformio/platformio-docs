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

"""Every output directory, docs link target and external host in one place."""

import os
from urllib.parse import ParseResult, urlparse, urlunparse

from platformio import fs

DOCS_ROOT_DIR = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
)
CONTENT_DIR = os.path.join(DOCS_ROOT_DIR, "docs")

REGISTRY_URL = "https://registry.platformio.org"
DOCS_SITE_URL = "https://docs.piolabs.com"
EDIT_URL = (
    "https://github.com/platformio/platformio-docs/tree/develop/scripts/docspregen"
)

GENERATED_MARKER = "<!-- begin_platforms -->"

# Output directories (doc paths relative to `docs/`)
PLATFORMS_DIR = "hardware/platforms"
FRAMEWORKS_DIR = "hardware/frameworks"
BOARDS_DIR = "hardware/boards"
DEBUG_PROBES_DIR = "debugging/probes"

# Generated or partly generated pages
BOARDS_INDEX_DOC = BOARDS_DIR + "/index"
DEBUGGING_DOC = "debugging/index"
DEBUGGING_SUPPORTED_DOC = "debugging/supported"
DEBUGGING_TOOLS_DOC = DEBUG_PROBES_DIR + "/index"

# Hand-written pages the generated content links to: (doc path, link text)
DOC_REFS = {
    "projectconf": (
        "reference/platformio-ini/index",
        "platformio.ini",
    ),
    "projectconf_env_platform": ("reference/platformio-ini/env/platform", "platform"),
    "projectconf_env_framework": (
        "reference/platformio-ini/env/framework",
        "framework",
    ),
    "projectconf_env_board": ("reference/platformio-ini/env/board", "board"),
    "projectconf_upload_protocol": (
        "reference/platformio-ini/env/upload-protocol",
        "upload_protocol",
    ),
    "projectconf_debug_tool": ("reference/platformio-ini/env/debug-tool", "debug_tool"),
    "piodebug": (DEBUGGING_DOC, "Debugging"),
    "debugging_tools": (DEBUGGING_TOOLS_DOC, "Tools & Debug Probes"),
    "platformio_udev_rules": ("core/install/udev-rules", "udev rules"),
    "cmd_boards": ("reference/cli/pio-boards", "pio boards"),
}


def slugify(name):
    """URL slug used for generated pages: lowercase, no "_" or "."."""
    return name.lower().replace("_", "-").replace(".", "-")


def platform_doc(name):
    return "%s/%s" % (PLATFORMS_DIR, slugify(name))


def framework_doc(name):
    return "%s/%s" % (FRAMEWORKS_DIR, slugify(name))


def board_doc(platform, board_id):
    return "%s/%s/%s" % (BOARDS_DIR, slugify(platform), slugify(board_id))


def debug_probe_doc(tool):
    return "%s/%s" % (DEBUG_PROBES_DIR, tool)


def partial_name(name, kind):
    """Hand-written content imported into a generated page."""
    return "_%s-%s.md" % (slugify(name), kind)


def partials_for(doc):
    directory = os.path.join(CONTENT_DIR, os.path.dirname(doc))
    name = os.path.basename(doc)
    return {
        kind: partial
        for kind in ("extra", "debug")
        for partial in [partial_name(name, kind)]
        if os.path.isfile(os.path.join(directory, partial))
    }


def doc_file(doc):
    """File name (with extension) of a document path, e.g. for links."""
    for ext in (".mdx", ".md"):
        if os.path.isfile(os.path.join(CONTENT_DIR, doc + ext)):
            return doc + ext
    if doc.startswith((PLATFORMS_DIR + "/", FRAMEWORKS_DIR + "/")):
        return doc + (".mdx" if partials_for(doc) else ".md")
    return doc + ".md"


def registry_package_url(type_, owner, name):
    if type_ == "library":
        type_ = "libraries"
    else:
        type_ += "s"
    return f"{REGISTRY_URL}/{type_}/{owner}/{name}"


def campaign_url(url, source="docs.piolabs.com", medium="docs"):
    data = urlparse(url)
    query = data.query
    if query:
        query += "&"
    query += "utm_source=%s&utm_medium=%s" % (source, medium)
    return urlunparse(
        ParseResult(
            data.scheme, data.netloc, data.path, data.params, query, data.fragment
        )
    )


def docs_site_platform_url(name):
    return "%s/%s" % (DOCS_SITE_URL, platform_doc(name))


def docs_site_framework_url(name):
    return "%s/%s" % (DOCS_SITE_URL, framework_doc(name))


def default_examples_dir():
    """Project examples of the Core that runs the generator."""
    return os.path.join(fs.get_source_dir(), "..", "examples")
