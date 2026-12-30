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

import pytest

from docspregen import blocks, core


class FakePlatform:
    def __init__(self, name):
        self.name = name
        self.title = name.title()
        self.description = "About %s" % name


class FakeFactory:
    @staticmethod
    def new(name):
        return FakePlatform(name)


@pytest.fixture(autouse=True)
def fake_core(monkeypatch):
    monkeypatch.setattr(blocks, "PlatformFactory", FakeFactory)
    monkeypatch.setattr(
        core,
        "get_frameworks",
        lambda: [
            {"name": "arduino", "title": "Arduino", "description": "A | B"},
            {"name": "mbed", "title": "Mbed", "description": "Mbed OS"},
        ],
    )


def board(id_, name, debug=None, platform="atmelavr"):
    return {
        "id": id_,
        "name": name,
        "platform": platform,
        "vendor": "Vendor",
        "mcu": "atmega328p",
        "fcpu": 16000000,
        "rom": 32768,
        "ram": 2048,
        "debug": debug,
        "frameworks": ["arduino"],
    }


ONBOARD = {"tools": {"stlink": {"onboard": True}}}
EXTERNAL = {"tools": {"jlink": {}}}


def test_boards_table_sorted_by_name_with_debug_column(content_dir):
    table = blocks.generate_boards_table(
        "hardware/platforms/atmelavr",
        [board("b", "Bravo", ONBOARD), board("a", "Alpha", EXTERNAL), board("c", "C")],
    )
    lines = table.split("\n")
    assert lines[0] == "| Name | Platform | Debug | MCU | Frequency | Flash | RAM |"
    assert [row.split(" | ")[0] for row in lines[2:]] == [
        "| [Alpha](../boards/atmelavr/a.md)",
        "| [Bravo](../boards/atmelavr/b.md)",
        "| [C](../boards/atmelavr/c.md)",
    ]
    assert [row.split(" | ")[2] for row in lines[2:]] == [
        "External",
        "On-board",
        "No",
    ]
    assert "| ATMEGA328P | 16MHz | 32KB | 2KB |" in lines[2]


def test_boards_table_skips_columns(content_dir):
    table = blocks.generate_boards_table(
        "hardware/index", [board("a", "A")], skip_columns=["Platform", "Debug"]
    )
    assert table.split("\n")[0] == "| Name | MCU | Frequency | Flash | RAM |"


def test_frameworks_contents_lists_only_the_given_ones(content_dir):
    lines = blocks.generate_frameworks_contents("hardware/index", ["arduino"])
    assert lines[0] == "## Frameworks"
    assert "[Arduino](./frameworks/arduino.md) | A \\| B |" in lines[1]
    assert "Mbed" not in lines[1]
    assert blocks.generate_frameworks_contents("hardware/index", []) == []


def test_platforms_contents(content_dir):
    lines = blocks.generate_platforms_contents(
        "hardware/index", ["stm", "avr"], level=3
    )
    assert lines[0] == "### Platforms"
    assert lines[1].index("Avr") < lines[1].index("Stm")


def test_debug_contents_split_by_probe_kind(content_dir):
    lines = blocks.generate_debug_contents(
        "hardware/platforms/atmelavr",
        [board("a", "Alpha", ONBOARD), board("b", "Bravo", EXTERNAL)],
        skip_board_columns=["Platform"],
    )
    text = "\n".join(lines)
    assert "#### Boards with an on-board debug probe" in text
    assert "#### Boards that need an external debug probe" in text
    assert "<DebugExtra />" not in text
    assert "<DebugExtra />" in "\n".join(
        blocks.generate_debug_contents(
            "x/y", [board("a", "A", ONBOARD)], has_extra=True
        )
    )


def test_debug_contents_empty_without_debug_boards(content_dir):
    assert blocks.generate_debug_contents("x/y", [board("a", "A")]) == []


def test_boards_by_vendor_groups_and_sorts(content_dir):
    other = board("z", "Zed")
    other["vendor"] = "Acme"
    lines = blocks.generate_boards_by_vendor("hardware/index", [board("a", "A"), other])
    assert [line for line in lines if line.startswith("###")] == [
        "### Acme",
        "### Vendor",
    ]
