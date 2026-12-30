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

"""Data loaded from PlatformIO Core and the PlatformIO Registry."""

import functools
import os
import re

import click
from platformio.package.manager.platform import PlatformPackageManager
from platformio.platform.factory import PlatformFactory

from . import paths

SKIP_DEBUG_TOOLS = ["esp-bridge", "esp-builtin", "dfu"]

STATIC_FRAMEWORK_DATA = {
    "arduino": {
        "title": "Arduino",
        "description": (
            "Arduino Wiring-based Framework allows writing cross-platform software "
            "to control devices attached to a wide range of Arduino boards to "
            "create all kinds of creative coding, interactive objects, spaces "
            "or physical experiences."
        ),
    },
    "cmsis": {
        "title": "CMSIS",
        "description": (
            "Vendor-independent hardware abstraction layer for the Cortex-M processor series"
        ),
    },
    "freertos": {
        "title": "FreeRTOS",
        "description": (
            "FreeRTOS is a real-time operating system kernel for embedded devices "
            "that has been ported to 40 microcontroller platforms."
        ),
    },
}


@functools.cache
def registry_client():
    return PlatformPackageManager().get_registry_client_instance()


def installed_platforms():
    return PlatformPackageManager().get_installed()


def installed_boards():
    return PlatformPackageManager().get_installed_boards()


def install_platforms():
    print("Installing platforms...")
    page = 1
    pm = PlatformPackageManager()
    while True:
        result = registry_client().list_packages(
            qualifiers=dict(types=["platform"]), page=page
        )
        for item in result["items"]:
            spec = "%s/%s" % (item["owner"]["username"], item["name"])
            skip_conds = [
                item["owner"]["username"] != "platformio",
                item["tier"] == "community",
            ]
            if all(skip_conds):
                click.secho("Skip community platform: %s" % spec, fg="yellow")
                continue
            pm.install(spec, skip_dependencies=True)
        page += 1
        if not result["items"] or result["page"] * result["limit"] >= result["total"]:
            break


@functools.cache
def get_frameworks():
    items = {}
    for platform in installed_platforms():
        p = PlatformFactory.new(platform)
        for name, options in (p.frameworks or {}).items():
            if name in items:
                continue
            if name in STATIC_FRAMEWORK_DATA:
                items[name] = dict(
                    name=name,
                    title=STATIC_FRAMEWORK_DATA[name]["title"],
                    description=STATIC_FRAMEWORK_DATA[name]["description"],
                )
                continue
            title = options.get("title") or name.title()
            description = options.get("description")
            if "package" in options:
                regdata = registry_client().get_package(
                    "tool",
                    p.packages[options["package"]].get("owner", "platformio"),
                    options["package"],
                )
                title = regdata["title"] or title
                description = regdata["description"]
            items[name] = dict(name=name, title=title, description=description)
    return sorted(items.values(), key=lambda item: item["name"])


def is_compat_platform_and_framework(platform, framework):
    p = PlatformFactory.new(platform)
    return framework in (p.frameworks or {}).keys()


@functools.cache
def debug_probe_title(tool):
    path = os.path.join(paths.CONTENT_DIR, paths.debug_probe_doc(tool) + ".md")
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as fp:
            match = re.search(r"^# (.+?)(?: \{#[^}]+\})?$", fp.read(), re.M)
            if match:
                return match.group(1)
    return tool
