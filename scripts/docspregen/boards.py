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

"""Board pages and the boards index."""

from platformio import fs
from platformio.platform.factory import PlatformFactory

from . import core, paths
from .blocks import generate_frameworks_contents
from .markdown import front_matter, link, md_escape, md_table, ref
from .writer import write_doc


def update_boards():
    print("Updating boards...")
    doc = paths.BOARDS_INDEX_DOC
    lines = [
        front_matter(
            "Boards",
            "All boards supported by PlatformIO, grouped by development platform.",
        )
    ]
    lines.append("# Boards")
    lines.append(
        "Every board PlatformIO supports, grouped by development platform. Each "
        "board page shows the board ID to use in the %s option, the hardware "
        "specification, and the upload and debugging options."
        % ref(doc, "projectconf_env_board")
    )
    lines.append(
        "To search boards from the command line, use %s." % ref(doc, "cmd_boards")
    )

    platforms = {}
    installed_boards = core.installed_boards()
    for data in installed_boards:
        platforms.setdefault(data["platform"], []).append(data)

    for platform, boards in sorted(platforms.items()):
        p = PlatformFactory.new(platform)
        lines.append("## %s" % md_escape(p.title))
        lines.append(
            "\n".join(
                "- %s"
                % link(doc, paths.board_doc(platform, board["id"]), board["name"])
                for board in sorted(boards, key=lambda item: item["name"])
            )
        )
    write_doc(doc, "\n\n".join(lines))

    for data in installed_boards:
        update_embedded_board(data)


def update_embedded_board(board):
    doc = paths.board_doc(board["platform"], board["id"])
    platform = PlatformFactory.new(board["platform"])
    board_config = platform.board_config(board["id"])

    board_manifest_url = platform.repository_url
    assert board_manifest_url
    if board_manifest_url.endswith(".git"):
        board_manifest_url = board_manifest_url[:-4]
    board_manifest_url += "/blob/master/boards/%s.json" % board["id"]

    variables = dict(
        id=board["id"],
        name=md_escape(board["name"]),
        platform=board["platform"],
        mcu=board_config.get("build", {}).get("mcu", ""),
        f_cpu=board["fcpu"],
        upload_protocol=board_config.get("upload.protocol", ""),
    )

    lines = [
        front_matter(
            board["name"],
            "%s (%s, %dMHz, %s flash, %s RAM): PlatformIO board ID, configuration, "
            "uploading and debugging."
            % (
                board["name"],
                board["mcu"].upper(),
                int(int(board["fcpu"]) / 1000000),
                fs.humanize_file_size(board["rom"]),
                fs.humanize_file_size(board["ram"]),
            ),
            displayed_sidebar="hardware",
        )
    ]
    lines.append("# %s" % md_escape(board["name"]))
    lines.append("## Hardware")
    lines.append(
        "Platform %s: %s"
        % (
            link(doc, paths.platform_doc(board["platform"]), platform.title),
            md_escape(platform.description),
        )
    )
    lines.append(
        md_table(
            ["Specification", "Value"],
            [
                ["**Microcontroller**", md_escape(board["mcu"].upper(), table=True)],
                ["**Frequency**", "%dMHz" % int(int(board["fcpu"]) / 1000000)],
                ["**Flash**", fs.humanize_file_size(board["rom"])],
                ["**RAM**", fs.humanize_file_size(board["ram"])],
                [
                    "**Vendor**",
                    "[%s](%s)"
                    % (
                        md_escape(board["vendor"], table=True),
                        paths.campaign_url(board["url"]),
                    ),
                ],
            ],
        )
    )

    # Configuration
    lines.append("## Configuration")
    lines.append(
        "Use the board ID `%s` in the %s option of %s:"
        % (board["id"], ref(doc, "projectconf_env_board"), ref(doc, "projectconf"))
    )
    lines.append(
        "```ini\n[env:{id}]\nplatform = {platform}\nboard = {id}\n```".format(
            **variables
        )
    )
    lines.append(
        "To override a setting of the board manifest [{id}.json]({url}) in a project "
        "environment, use an option named `board_` followed by the setting's JSON "
        "path, for example `board_build.mcu` or `board_build.f_cpu`:".format(
            url=board_manifest_url, **variables
        )
    )
    lines.append(
        "```ini\n"
        "[env:{id}]\n"
        "platform = {platform}\n"
        "board = {id}\n"
        "\n"
        "; change microcontroller\n"
        "board_build.mcu = {mcu}\n"
        "\n"
        "; change MCU frequency\n"
        "board_build.f_cpu = {f_cpu}L\n"
        "```".format(**variables)
    )

    # Uploading
    upload_protocols = sorted(set(board_config.get("upload.protocols", [])))
    if len(upload_protocols) > 1:
        lines.append("## Uploading")
        lines.append("%s supports these upload protocols:" % variables["name"])
        lines.append(
            "\n".join("- `%s`" % protocol for protocol in upload_protocols)
        )
        lines.append("The default is `%s`." % variables["upload_protocol"])
        lines.append(
            "To use another one, set the %s option:"
            % ref(doc, "projectconf_upload_protocol")
        )
        lines.append(
            "```ini\n"
            "[env:{id}]\n"
            "platform = {platform}\n"
            "board = {id}\n"
            "\n"
            "upload_protocol = {upload_protocol}\n"
            "```".format(**variables)
        )

    # Debugging
    lines.append("## Debugging")
    if not board.get("debug"):
        lines.append(
            "%s does not support the %s yet."
            % (ref(doc, "piodebug"), variables["name"])
        )
    else:
        default_debug_tool = board_config.get_debug_tool_name()
        has_onboard_debug = any(
            t.get("onboard") for (_, t) in board["debug"]["tools"].items()
        )
        if has_onboard_debug:
            lines.append(
                "The {name} has an on-board debug probe: {debug} works without extra "
                "hardware.".format(debug=ref(doc, "piodebug"), **variables)
            )
        else:
            lines.append(
                "The {name} has no on-board debug probe: {debug} needs one of the "
                "external probes below.".format(debug=ref(doc, "piodebug"), **variables)
            )
        lines.append(
            "Select the probe with the %s option in %s. If you do not set it, the "
            "probe marked as default is used."
            % (ref(doc, "projectconf_debug_tool"), ref(doc, "projectconf"))
        )
        lines.append(
            ":::warning\n\nMost debug probes need a driver or udev rules. See the "
            "probe's page for instructions.\n\n:::"
        )
        rows = []
        for tool_name, tool_data in sorted(board["debug"]["tools"].items()):
            rows.append(
                [
                    (
                        "`%s`" % tool_name
                        if tool_name in core.SKIP_DEBUG_TOOLS
                        else link(
                            doc,
                            paths.debug_probe_doc(tool_name),
                            core.debug_probe_title(tool_name),
                        )
                    ),
                    "Yes" if tool_data.get("onboard") else "",
                    "Yes" if tool_name == default_debug_tool else "",
                ]
            )
        lines.append(md_table(["Compatible probes", "On-board", "Default"], rows))

    if board["frameworks"]:
        lines.extend(generate_frameworks_contents(doc, board["frameworks"]))

    write_doc(doc, "\n\n".join(lines))
