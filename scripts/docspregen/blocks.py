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

"""Content blocks shared by several generated pages."""

import click
from platformio import fs
from platformio.platform.factory import PlatformFactory

from . import core, paths
from .markdown import component_name, link, md_escape, md_table, ref


def generate_boards_table(from_doc, boards, skip_columns=None):
    columns = ["Name", "Platform", "Debug", "MCU", "Frequency", "Flash", "RAM"]
    columns = [c for c in columns if not skip_columns or c not in skip_columns]
    rows = []
    for data in sorted(boards, key=lambda item: item["name"]):
        has_onboard_debug = data.get("debug") and any(
            t.get("onboard") for (_, t) in data["debug"]["tools"].items()
        )
        debug = "No"
        if has_onboard_debug:
            debug = "On-board"
        elif data.get("debug"):
            debug = "External"
        platform = PlatformFactory.new(data["platform"])
        values = {
            "Name": link(
                from_doc, paths.board_doc(data["platform"], data["id"]), data["name"]
            ),
            "Platform": link(
                from_doc, paths.platform_doc(data["platform"]), platform.title
            ),
            "Debug": debug,
            "MCU": md_escape(data["mcu"].upper(), table=True),
            "Frequency": "%dMHz" % int(data["fcpu"] / 1000000.0),
            "Flash": fs.humanize_file_size(data["rom"]),
            "RAM": fs.humanize_file_size(data["ram"]),
        }
        rows.append([values[c] for c in columns])
    return md_table(columns, rows)


def generate_frameworks_contents(from_doc, frameworks, level=2):
    if not frameworks:
        return []
    rows = []
    known = set()
    for framework in core.get_frameworks():
        known.add(framework["name"])
        if framework["name"] not in frameworks:
            continue
        rows.append(
            [
                link(
                    from_doc, paths.framework_doc(framework["name"]), framework["title"]
                ),
                md_escape(framework["description"], table=True),
            ]
        )
    if set(frameworks) - known:
        click.secho("Unknown frameworks %s " % (set(frameworks) - known), fg="red")
    return ["#" * level + " Frameworks", md_table(["Name", "Description"], rows)]


def generate_platforms_contents(from_doc, platforms, level=2):
    if not platforms:
        return []
    rows = []
    for name in sorted(platforms):
        p = PlatformFactory.new(name)
        rows.append(
            [
                link(from_doc, paths.platform_doc(p.name), p.title),
                md_escape(p.description, table=True),
            ]
        )
    return ["#" * level + " Platforms", md_table(["Name", "Description"], rows)]


def generate_debug_contents(from_doc, boards, skip_board_columns=None, has_extra=False):
    skip_board_columns = list(skip_board_columns or []) + ["Debug"]
    onboard_debug = [
        b
        for b in boards
        if b.get("debug")
        and any(t.get("onboard") for (_, t) in b["debug"]["tools"].items())
    ]
    external_debug = [b for b in boards if b.get("debug") and b not in onboard_debug]
    if not onboard_debug and not external_debug:
        return []

    lines = [
        "## Debugging",
        "%s works with the boards below without extra configuration."
        % ref(from_doc, "piodebug"),
    ]
    if has_extra:
        lines.append("<%s />" % component_name("debug"))
    lines.extend(
        [
            "### Debug probes",
            "Select a %s with the %s option in %s. Each board's page lists its "
            "compatible probes."
            % (
                link(from_doc, paths.DEBUGGING_TOOLS_DOC, "debug probe"),
                ref(from_doc, "projectconf_debug_tool"),
                ref(from_doc, "projectconf"),
            ),
            ":::warning\n\nMost debug probes need a driver or udev rules. See the "
            "probe's page for instructions.\n\n:::",
        ]
    )
    if onboard_debug:
        lines.extend(
            [
                "#### Boards with an on-board debug probe",
                "These boards are ready for debugging; no external probe is needed.",
                generate_boards_table(
                    from_doc, onboard_debug, skip_columns=skip_board_columns
                ),
            ]
        )
    if external_debug:
        lines.extend(
            [
                "#### Boards that need an external debug probe",
                "These boards support %s with an external debug probe. See each "
                "board's page for the compatible probes." % ref(from_doc, "piodebug"),
                generate_boards_table(
                    from_doc, external_debug, skip_columns=skip_board_columns
                ),
            ]
        )
    return lines


def generate_packages(from_doc, platform, packages, is_embedded):
    if not packages:
        return []
    rows = []
    for name, options in dict(sorted(packages.items())).items():
        if name == "toolchain-gccarmnoneeab":  # aceinna typo fix
            name = name + "i"
        package = core.registry_client().get_package(
            "tool", options.get("owner", "platformio"), name
        )
        url = paths.registry_package_url(
            "tool", package["owner"]["username"], package["name"]
        )
        rows.append(
            [
                "[%s](%s)" % (md_escape(package["name"], table=True), url),
                md_escape(package["description"], table=True),
            ]
        )
    lines = ["## Packages", md_table(["Name", "Description"], rows)]

    if is_embedded:
        if platform == "teensy":
            windows = (
                "Teensy programming uses only Windows built-in HID drivers. When "
                "Teensy is programmed to act as a USB Serial device, Windows XP, "
                "Vista, 7 and 8 require [this serial driver]"
                "(http://www.pjrc.com/teensy/serial_install.exe) is needed to access "
                "the COM port your program uses. No special driver installation is "
                "necessary on Windows 10."
            )
        else:
            windows = "Install the USB driver from the board manufacturer, if needed."
        lines.append(
            ":::warning\n\n"
            "**Linux:**\n\n"
            "- Install the %s.\n"
            "- On a Raspberry Pi, [enable the serial port]"
            "(https://hallard.me/enable-serial-port-on-raspberry-pi/).\n\n"
            "**Windows:**\n\n"
            "%s\n\n"
            ":::" % (ref(from_doc, "platformio_udev_rules"), windows)
        )
    return lines


def generate_boards_by_vendor(from_doc, boards, skip_columns=None):
    vendors = {}
    for board in boards:
        vendors.setdefault(board["vendor"], []).append(board)
    lines = [
        "## Boards",
        "To list the boards from the command line, use %s."
        % ref(from_doc, "cmd_boards"),
    ]
    for vendor, items in sorted(vendors.items()):
        lines.append("### %s" % md_escape(vendor))
        lines.append(generate_boards_table(from_doc, items, skip_columns=skip_columns))
    return lines
